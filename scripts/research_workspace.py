#!/usr/bin/env python3
"""Read and mechanically maintain the local prose research library (stdlib only)."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote
from urllib.error import URLError
from urllib.request import urlopen


STATUSES = {"proved", "conditional", "open", "refuted", "superseded"}
VERIFICATIONS = {"audited_prose", "author_prose", "primary_source", "computation", "not_proved"}
DEFAULT_ROOT = Path(__file__).resolve().parents[1]
PUBLIC_REVISION = "20d4380cf1a8d2d3c07d848aa573d5a2e77c4d8f"
PUBLIC_REPOSITORY = "Julian-Bruns/litt3"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    """Explicit maintenance commands are the only callers of this writer."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local_path(root, value):
    if not isinstance(value, str) or not value or Path(value).is_absolute():
        raise ValueError("expected a nonempty repository-relative path")
    path = (root / value).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("path escapes the repository")
    return path


def evidence_path(root, value):
    """Resolve either a small bundled certificate or external computation data."""
    if not isinstance(value, str) or not value or Path(value).is_absolute():
        raise ValueError("expected a nonempty repository-relative evidence path")
    store = (root.parent / "litt3-computation-data").resolve()
    path = (root / value).resolve()
    if not (path.is_relative_to(store) or path.is_relative_to(root / "Evidence")
            or path.is_relative_to(root / "scripts")):
        raise ValueError("expected a path under Evidence, scripts, or litt3-computation-data")
    return path


def load_library(root):
    library = read_json(root / "Research/library.json")
    if not isinstance(library, dict):
        raise ValueError("library.json must contain an object")
    for key in ("definitions", "theorems"):
        if not isinstance(library.get(key), list):
            raise ValueError(f"library.{key} must be an array")
    return library


def has_proof_heading(body):
    """Recognize Markdown headings, not ordinary prose containing 'proof'."""
    lines = body.splitlines()
    fenced = False
    fence_char = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            if not fenced:
                fenced, fence_char = True, stripped[0]
            elif stripped[0] == fence_char:
                fenced = False
            continue
        if fenced:
            continue
        heading = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        setext = index + 1 < len(lines) and re.fullmatch(r" {0,3}(?:=+|-+)\s*", lines[index + 1])
        label = heading.group(1) if heading else stripped if setext else None
        if label is not None:
            label = label.strip(" *_`")
            label = re.sub(r"^\d+(?:\.\d+)*[.)]?\s+", "", label)
            if re.match(r"(?i)^proof\b", label):
                return True
    return False


def validate(root):
    errors = []
    try:
        library = load_library(root)
    except (OSError, ValueError) as exc:
        return [str(exc)]
    if library.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    definitions, theorems, all_ids = {}, {}, set()
    for kind, target in (("definitions", definitions), ("theorems", theorems)):
        for record in library[kind]:
            if not isinstance(record, dict):
                errors.append(f"{kind}: record must be an object")
                continue
            identifier = record.get("id")
            if not isinstance(identifier, str) or not identifier:
                errors.append(f"{kind}: missing or invalid id")
                continue
            if identifier in all_ids:
                errors.append(f"duplicate id: {identifier}")
            all_ids.add(identifier)
            target[identifier] = record
            if not isinstance(record.get("title"), str) or not record["title"].strip():
                errors.append(f"{identifier}: missing title")

    def check_file(identifier, field, value):
        try:
            path = local_path(root, value)
            if not path.is_file():
                raise ValueError("file does not exist")
            return path
        except (OSError, ValueError) as exc:
            errors.append(f"{identifier}: {field} {value!r}: {exc}")
            return None

    for identifier, record in definitions.items():
        check_file(identifier, "path", record.get("path"))
    graph = {}
    for identifier, record in theorems.items():
        if not isinstance(record.get("status"), str) or record["status"] not in STATUSES:
            errors.append(f"{identifier}: invalid status {record.get('status')!r}")
        if not isinstance(record.get("verification"), str) or record["verification"] not in VERIFICATIONS:
            errors.append(f"{identifier}: invalid verification {record.get('verification')!r}")
        statement = check_file(identifier, "statement", record.get("statement"))
        if statement:
            try:
                body = statement.read_text(encoding="utf-8")
                if has_proof_heading(body):
                    errors.append(f"{identifier}: canonical statement contains a Proof heading")
                version = re.search(r"\bVersion\s*(\d+)\b", body[:800], re.IGNORECASE)
                if version and record.get("statement_version") != int(version.group(1)):
                    errors.append(
                        f"{identifier}: statement_version {record.get('statement_version')!r}"
                        f" disagrees with Version{version.group(1)} in the statement"
                    )
                if "statement_sha256" in record and record["statement_sha256"] != digest(statement):
                    errors.append(f"{identifier}: statement_sha256 mismatch (statement drift)")
            except (OSError, UnicodeError) as exc:
                errors.append(f"{identifier}: unreadable statement: {exc}")
        if record.get("proof") is not None:
            proof = check_file(identifier, "proof", record["proof"])
            if proof and "proof_sha256" in record and record["proof_sha256"] != digest(proof):
                errors.append(f"{identifier}: proof_sha256 mismatch (proof drift)")
        elif record.get("status") == "proved":
            errors.append(f"{identifier}: proved theorem requires a proof")
        supporting_proofs = record.get("supporting_proofs", [])
        if not isinstance(supporting_proofs, list) or any(not isinstance(item, str) for item in supporting_proofs):
            errors.append(f"{identifier}: supporting_proofs must be an array of repository-relative paths")
        else:
            for supporting_proof in supporting_proofs:
                if not supporting_proof.startswith("Proofs/"):
                    errors.append(f"{identifier}: supporting proof must be in Proofs/: {supporting_proof}")
                check_file(identifier, "supporting proof", supporting_proof)
        if record.get("source") is not None:
            check_file(identifier, "source", record["source"])
        audits = record.get("audits", [])
        if not isinstance(audits, list):
            errors.append(f"{identifier}: audits must be an array")
        else:
            for audit in audits:
                check_file(identifier, "audit", audit)
        legacy_dependencies = record.get("legacy_dependencies", [])
        if not isinstance(legacy_dependencies, list) or any(not isinstance(item, str) for item in legacy_dependencies):
            errors.append(f"{identifier}: legacy_dependencies must be an array of repository-relative paths")
        else:
            for legacy_dependency in legacy_dependencies:
                check_file(identifier, "legacy dependency", legacy_dependency)
        evidence = record.get("evidence_files", [])
        if not isinstance(evidence, list) or any(not isinstance(item, str) for item in evidence):
            errors.append(f"{identifier}: evidence_files must be an array of sibling-data paths")
        else:
            for value in evidence:
                try:
                    if not evidence_path(root, value).is_file():
                        raise ValueError("file does not exist")
                except (OSError, ValueError) as exc:
                    errors.append(f"{identifier}: evidence {value!r}: {exc}")
        for field, registry in (("definitions", definitions), ("dependencies", theorems)):
            values = record.get(field)
            if not isinstance(values, list) or any(not isinstance(item, str) for item in values):
                errors.append(f"{identifier}: {field} must be an array of IDs")
                values = []
            for reference in values:
                if reference not in registry:
                    errors.append(f"{identifier}: unresolved {field} id {reference}")
                elif field == "dependencies" and record.get("status") == "proved" and registry[reference].get("status") != "proved":
                    errors.append(f"{identifier}: proved theorem depends on {registry[reference].get('status')} theorem {reference}")
            if field == "dependencies":
                graph[identifier] = [item for item in values if item in theorems]
    # Canonical files must not silently disappear from the continuation library.
    registered = {record.get("path") for record in definitions.values()}
    registered.update(record.get("statement") for record in theorems.values())
    registered.update(record.get("proof") for record in theorems.values())
    for record in theorems.values():
        registered.update(record.get("supporting_proofs", []))
    for folder in ("Definitions", "Theorems", "Proofs"):
        for path in (root / folder).rglob("*.md"):
            relative = path.relative_to(root).as_posix()
            if path.name != "README.md" and relative not in registered:
                errors.append(f"unregistered canonical file: {relative}")
    # Iterative DFS avoids recursion limits on large libraries.
    colors = {}
    for start in graph:
        if colors.get(start):
            continue
        colors[start] = 1
        stack = [(start, iter(graph[start]))]
        while stack:
            current, edges = stack[-1]
            child = next(edges, None)
            if child is None:
                colors[current] = 2
                stack.pop()
            elif colors.get(child) == 1:
                errors.append(f"dependency cycle: {current} -> {child}")
            elif not colors.get(child):
                colors[child] = 1
                stack.append((child, iter(graph[child])))
    state_path = root / "Research/state.json"
    try:
        state = read_json(state_path) if state_path.is_file() else {"active_target_ids": []}
        if not isinstance(state, dict) or not isinstance(state.get("active_target_ids"), list):
            errors.append("state.active_target_ids must be an array")
        else:
            for identifier in state["active_target_ids"]:
                if not isinstance(identifier, str) or identifier not in theorems:
                    errors.append(f"state: unresolved active target {identifier!r}")
    except (OSError, ValueError) as exc:
        errors.append(f"state: {exc}")
    return errors


def find_record(library, identifier):
    for record in library["definitions"] + library["theorems"]:
        if record["id"] == identifier:
            return record
    raise ValueError(f"unknown id: {identifier}")


def archive_entries(root):
    manifest = root / "Research/public_archive.tsv"
    if not manifest.is_file():
        return []
    return [(statement, proof)
            for line in manifest.read_text(encoding="utf-8").splitlines()
            for statement, _, proof in [line.partition("\t")]]


def archive_url(path, raw=False):
    host = "https://raw.githubusercontent.com" if raw else "https://github.com"
    route = "" if raw else "/blob"
    return f"{host}/{PUBLIC_REPOSITORY}{route}/{PUBLIC_REVISION}/{quote(path)}"


def display(root, identifier, proof=False, archive=False):
    if archive:
        entries = [(statement, argument) for statement, argument in archive_entries(root)
                   if identifier in (statement, Path(statement).stem)]
        if len(entries) != 1:
            raise ValueError("use an exact archive ID or the statement path from lookup --archive")
        statement, argument = entries[0]
        path = argument if proof else statement
        if not path:
            raise ValueError(f"{identifier}: no paired proof in the public index")
        with urlopen(archive_url(path, raw=True), timeout=15) as response:
            return response.read().decode("utf-8")
    record = find_record(load_library(root), identifier)
    path = record.get("proof") if proof else record.get("statement", record.get("path"))
    if not path:
        raise ValueError(f"{identifier}: no proof recorded")
    body = local_path(root, path).read_text(encoding="utf-8")
    if proof or "statement" not in record:
        return body
    metadata = [f"Status: {record['status']} | Verification: {record['verification']}"]
    metadata.append("Audits: " + (", ".join(record.get("audits", [])) or "none recorded"))
    if record.get("supporting_proofs"):
        metadata.append("Supporting proofs: " + ", ".join(record["supporting_proofs"]))
    return "\n".join(metadata) + "\n\n" + body


def dependencies(root, identifier):
    library = load_library(root)
    find_record(library, identifier)
    seen, lines, stack = set(), [], [(identifier, 0)]
    while stack:
        current, depth = stack.pop()
        record = find_record(library, current)
        repeat = current in seen
        lines.append(f"{'  ' * depth}{current} [{record.get('status', 'definition')}]" + (" (already shown)" if repeat else ""))
        if repeat:
            continue
        seen.add(current)
        for legacy_path in record.get("legacy_dependencies", []):
            lines.append(f"{'  ' * (depth + 1)}{legacy_path} [legacy proof input; unpromoted]")
        for value in record.get("evidence_files", []):
            lines.append(f"{'  ' * (depth + 1)}{value} [computational evidence]")
        edges = record.get("definitions", []) + record.get("dependencies", [])
        stack.extend((child, depth + 1) for child in reversed(edges))
    return "\n".join(lines)


def search(root, words):
    terms = " ".join(words).casefold().split()
    library = load_library(root)
    results = []
    for record in library["definitions"] + library["theorems"]:
        metadata = " ".join(str(record.get(key, "")) for key in ("id", "title", "scope", "source", "evidence_files"))
        if all(term in metadata.casefold() for term in terms):
            results.append(f"canonical\t{record['id']}\t{record['title']}")
    inventory_path = root / "Research/legacy_inventory.json"
    if len(results) < 20 and inventory_path.exists():
        inventory = read_json(inventory_path)
        for record in inventory["entries"]:
            metadata = f"{record['title']} {record['path']}".casefold()
            if all(term in metadata for term in terms):
                results.append(f"{record['classification']}\t{record['path']}\t{record['title']}")
                if len(results) >= 20:
                    break
    return "\n".join(results[:20])


def keywords(text):
    return set(re.findall(r"[^\W_]+", text.casefold()))


def ranked(rows, terms, limit):
    """Rank IDs and short descriptions without opening statements or proofs."""
    matches = []
    for label, summary, reference in rows:
        label_words, summary_words = keywords(label), keywords(summary)
        primary = len(terms & label_words)
        secondary = len(terms & summary_words)
        covered = len(terms & (label_words | summary_words))
        if covered:
            matches.append((-covered, -primary, -secondary, label, summary, reference))
    return sorted(matches)[:limit]


def lookup(root, words, mode, limit, show=False):
    terms = keywords(" ".join(words))
    if not terms:
        raise ValueError("enter at least one search term")
    sections = []
    if mode in {"active", "both"}:
        library = load_library(root)
        rows = [
            (record["id"], record.get("summary") or record["title"], record["statement"])
            for record in library["theorems"]
        ]
        sections.append(("Active", rows, False))
    if mode in {"archive", "both"}:
        rows = [
            (statement, Path(statement).stem.replace("_", " "), statement)
            for statement, _ in archive_entries(root)
        ]
        sections.append(("Public archive", rows, True))
    if mode == "routes":
        contents = (root / "Research/CONTROLS.md").read_text(encoding="utf-8")
        rows = [
            (title, detail, "Research/CONTROLS.md")
            for title, detail in re.findall(r"^- \*\*(.+?)\*\*\s*(.*)$", contents, re.MULTILINE)
        ]
        sections.append(("Controls and previously studied routes", rows, False))
    output = []
    for heading, rows, archive in sections:
        winners = ranked(rows, terms, limit)
        output.append(f"{heading}:")
        for _, _, _, label, summary, reference in winners:
            destination = archive_url(reference) if archive else reference
            output.append(f"  {label}\n    {summary}\n    {destination}")
        if not winners:
            output.append("  No matching entries.")
        if show and winners:
            _, _, _, label, _, reference = winners[0]
            output.append(display(root, reference if archive else label, archive=archive))
    return "\n".join(output)


def proof_excerpt(body, outline, section):
    pattern = re.compile(r"^(#{1,6}) +(.+)$", re.MULTILINE)
    headings = list(pattern.finditer(body))
    if outline:
        return "\n".join(heading[0] for heading in headings) + "\n"
    if section:
        matches = [i for i, heading in enumerate(headings)
                   if section.casefold() in heading[2].casefold()]
        if len(matches) != 1:
            raise ValueError("section must match exactly one heading; use proof --outline")
        i = matches[0]
        start = headings[i]
        stop = next((h.start() for h in headings[i + 1:] if len(h[1]) <= len(start[1])), len(body))
        return body[start.start():stop]
    return body


def check_index(root):
    text = (root / "Theorems/README.md").read_text(encoding="utf-8")
    entries = re.findall(r"^\s*- \[[^\]]+\]\(([^\s)]+)\)\s*$", text, re.MULTILINE)
    expected = sorted(t["statement"].removeprefix("Theorems/") for t in load_library(root)["theorems"])
    if sorted(entries) != expected:
        raise ValueError("the theorem index must list each registered statement exactly once")


def inventory(root):
    paths = set()
    for folder in ("routes", "archive", "tasks"):
        paths.update((root / folder).rglob("*.md"))
    excluded = {"readme", "update", "structure", "agents", "changelog", "license", "contributing", "code_of_conduct", "security"}
    paths.update(path for path in root.glob("*.md") if path.stem.casefold() not in excluded)
    entries = []
    for path in sorted(paths):
        relative = path.relative_to(root).as_posix()
        # Resolve through the same boundary check used by the read commands.
        path = local_path(root, relative)
        raw = path.read_bytes()
        body = raw.decode("utf-8", errors="replace")
        title = next((line.lstrip("# ").strip() for line in body.splitlines() if re.match(r"^#{1,6}\s+", line)), path.stem)
        lower = relative.casefold()
        if re.search(r"(?im)^\s*(?:>\s*)?(?:\*\*)?(?:redirect\b|moved to\b|canonical (?:statement|location)\s*:)", body):
            classification = "redirect"
        elif "audit" in lower:
            classification = "audit_reference_only"
        elif lower.startswith("archive/") or any(word in Path(lower).stem for word in ("frontier", "checkpoint", "session", "handoff")):
            classification = "historical_checkpoint"
        else:
            classification = "legacy_unreviewed"
        entries.append({"path": relative, "title": title, "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "classification": classification})
    value = {"schema_version": 1, "entries": entries}
    write_json(root / "Research/legacy_inventory.json", value)
    return len(entries)


def stamp(root):
    library = load_library(root)
    pending = []
    for record in library["theorems"]:
        actual = digest(local_path(root, record["statement"]))
        if "statement_sha256" in record:
            if record["statement_sha256"] != actual:
                raise ValueError(f"{record['id']}: statement_sha256 mismatch; existing hashes are never updated")
        else:
            pending.append((record, actual))
    for record, actual in pending:
        record["statement_sha256"] = actual
    if pending:
        write_json(root / "Research/library.json", library)
    return len(pending)


def check_links(root):
    """Check local artifact links; this explicit command reads canonical proofs."""
    pattern = re.compile(r'\[[^\]\n]*\]\((?:<([^>\n]+)>|([^\s)]+))(?:\s+[\"\x27][^\"\x27]*[\"\x27])?\)')
    artifact = re.compile(r'\.(?:md|json|jsonl|log|py|sage|zip|png|pdf|txt|gz|sobj|u8|tsv|bin)$')
    errors, count = [], 0
    for folder in ("Definitions", "Theorems", "Proofs", "Research", "Evidence"):
        for path in sorted((root / folder).rglob("*.md")):
            body = path.read_text(encoding="utf-8")
            for match in pattern.finditer(body):
                target = match.group(1) or match.group(2)
                if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target) or target.startswith("#"):
                    continue
                destination = unquote(target.split("#", 1)[0].split("?", 1)[0])
                # File suffixes distinguish destinations from math such as J[p](k).
                if not artifact.search(destination):
                    continue
                count += 1
                if not (path.parent / destination).is_file():
                    line = body.count("\n", 0, match.start()) + 1
                    errors.append(f"{path.relative_to(root)}:{line}: missing linked file {destination}")
    return count, errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "links", "show", "proof", "dependencies", "frontier", "resume",
                 "search", "lookup", "index", "inventory", "stamp"):
        command = commands.add_parser(name)
        command.add_argument("--root", type=Path, default=argparse.SUPPRESS)
        if name in {"show", "proof", "dependencies"}:
            command.add_argument("id")
            if name in {"show", "proof"}:
                command.add_argument("--archive", action="store_true")
            if name == "proof":
                output = command.add_mutually_exclusive_group()
                output.add_argument("--outline", action="store_true")
                output.add_argument("--section")
        elif name == "search":
            command.add_argument("words", nargs="+")
        elif name == "lookup":
            command.add_argument("words", nargs="+")
            command.add_argument("--limit", type=int, choices=range(1, 21), default=3)
            command.add_argument("--show", action="store_true")
            sources = command.add_mutually_exclusive_group()
            for mode in ("archive", "both", "routes"):
                sources.add_argument(f"--{mode}", dest="mode", action="store_const", const=mode)
            command.set_defaults(mode="active")
        elif name == "index":
            command.add_argument("--check", action="store_true", required=True)
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        if args.command == "validate":
            errors = validate(root)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print("Workspace valid (structure only; no mathematical verification).")
        elif args.command == "links":
            count, errors = check_links(root)
            if errors:
                print("\n".join(errors), file=sys.stderr)
                return 1
            print(f"Checked {count} local artifact links in canonical Markdown; all targets exist.")
        elif args.command in {"show", "proof"}:
            body = display(root, args.id, proof=args.command == "proof", archive=args.archive)
            if args.command == "proof":
                body = proof_excerpt(body, args.outline, args.section)
            print(body, end="")
        elif args.command == "dependencies":
            print(dependencies(root, args.id))
        elif args.command in {"frontier", "resume"}:
            print((root / "Research/STATE.md").read_text(encoding="utf-8"), end="")
        elif args.command == "search":
            print(search(root, args.words))
        elif args.command == "lookup":
            if args.show and args.mode == "routes":
                raise ValueError("open Research/CONTROLS.md for the complete route notes")
            print(lookup(root, args.words, args.mode, args.limit, args.show))
        elif args.command == "index":
            check_index(root)
            print("Theorem index matches the registry.")
        elif args.command == "inventory":
            print(f"Indexed {inventory(root)} legacy Markdown files.")
        elif args.command == "stamp":
            print(f"Recorded {stamp(root)} missing statement hashes.")
    except (OSError, ValueError, KeyError, TypeError, URLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
