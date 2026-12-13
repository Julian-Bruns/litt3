"""Distinct-zero certificates in characteristic three, starting at genus two.

Use certificates(f) for one squarefree branch polynomial over a finite
field. The lower bound is thirty_sixths/36. For comparison with older
batches, sixths is rounded down. Only sixths=4 proves a numeric score.
'bridge' also certifies the escaping maximum by an actual common cover.
'paired' detects the two-and-six family with a nonhyperelliptic sextic.
'CD' counts mixed doubles over hyperelliptic cubics and records new maxima.
'cyclic_step' gives the best conjugate pair score over cyclic cubics or
the full score on the cubic itself.
'cubic_step' tests the classes from opposite triples after a double. Scores
there and in '23T' examples are in thirty-sixths. 'imprimitive'
decides the existence of a Tango class at imprimitive degree six.

One worker, one JSON record per completed key. To run or resume:
  sage -python genus_two_score_search.py --out /tmp/zeros.jsonl --degrees 1 2
Use --check for the independent enumeration and --report for saved counts.
The output stores orbits of labelled choices, not isomorphism classes
of upper curves. C means cubic and D means double, in order from the base.
"""

import argparse
import json
import sys
from collections import Counter
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from random import Random
from time import perf_counter

from cyclic_cubic_doubles import check_projections, cyclic_doubles, shifted_pairs
from genus_four_mixed_doubles import mixed_doubles
from genus_three_tango_cubics import cubic_witnesses, ring
from hyperelliptic_zero_test import fixed_descendant, maximal_lines, tango_count
from sage.all import GF, PolynomialRing, matrix, vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "quotient_geometry"))
try:
    from genus_two_branch_sets import (
        genus_two_key,
        model_from_key,
        moduli_representatives,
        ordered_field,
        ratio,
    )
    from genus_two_elliptic_moves import certified_degree, labels_over
finally:
    sys.path.pop(0)


def field_digits(t):
    if t.parent().degree() == 1:
        return (int(t),)
    return tuple(map(int, t.polynomial().list()))


def split(f):
    r = int(f.base_ring().degree())
    d = lcm(*(int(p.degree()) for p, e in f.factor()))
    R = ring(r * d)
    pts = sorted(R(f).roots(multiplicities=False), key=field_digits)
    if f.degree() % 2:
        pts.append(None)
    assert len(pts) == f.degree() + f.degree() % 2
    return tuple(pts), r * d


def chart(A, B):
    # Normalize E to y^2=x^3+x^2+c, taking the first point to infinity.
    t = A[0]

    def mv(z):
        if t is None:
            return z
        return 1 / (z - t) if z is not None else t.parent().zero()

    x, y, z = map(mv, A[1:])
    a = -x - y - z
    if not a:
        return None, None
    u = (x * y + y * z + z * x) / a
    c = -((x - u) * (y - u) * (z - u)) / a**3
    return c, [(mv(v) - u) / a for v in B]


def cubic(pts, I):
    c, B = chart([pts[i] for i in I], [t for j, t in enumerate(pts) if j not in I])
    if c is None:
        return None
    s = ring(c.parent().degree()).gen()
    d = c**3
    F = s**3 + s**2 + d
    U = s**3 - c * s + d
    V = (s + c) ** 2
    for a in B:
        F *= U - a * V
    return F


def double(pts, I):
    a, b = (pts[i] for i in I)
    vals = [ratio(t, a, b) for i, t in enumerate(pts) if i not in I]
    s = ring(vals[0].parent().degree()).gen()
    F = s.parent().one()
    for r in vals:
        F *= s**2 - r
    return F, vals


def ruled_out_quartic(c, roots):
    """Fast necessary condition for a fixed descendant after a cubic over genus three.

    G is monic quartic, H=t^3+t^2+c. The returned True proves failure.
    For the trace argument see the elliptic Cartier theorem.
    """
    t, u, v, w = roots
    x, y = t + u, v + w
    l, m = t * u, v * w
    g3, g2, g1, g0 = -x - y, l + m + x * y, -l * y - m * x, l * m
    # Descending coefficients of the Cartier polynomial with scalars cubed.
    a = 1 + g3
    if not a:
        return False
    c2 = c * c
    c3 = c2 * c
    c5 = c2 * c3
    b = c2 * g3 - c * g2 + g1 + g0
    h = -c3 * a + (c2 + c3) * g2 + c2 * g0
    d = c5 * (c * a - g3 - g2)
    e = c5 * c3 * g3
    diff = a * e - b * d
    # The quartic discriminant in characteristic three.
    if not diff**3 + h * h * (diff * diff + h * (h * a * e - a * d * d - b * b * e)):
        return False
    # Four distinct finite roots would have to be branch points.
    # At least one must lie above a zero of G. Test all four without
    # adjoining any of the three preimages.
    for t in roots:
        cube = t**3
        H, D = cube + t * t + c, cube - g2 * t + g1
        Z = t * D - g2 * H
        if not Z**3 + (H * D - Z) * H * D * D:
            return False
    return True


def cubic_profile(pts, I, check=False):
    if len(pts) == 8:
        c, roots = chart(
            [pts[i] for i in I], [t for j, t in enumerate(pts) if j not in I]
        )
        if c is None:
            return -1, 0
        if ruled_out_quartic(c, roots):
            if check:
                assert profile(cubic(pts, I), True) == (0, 0)
            return 0, 0
    return profile(cubic(pts, I), check)


def encoded_bridges(r):
    """Common degrees indexed by the coordinate encoding of a saved batch."""
    if r not in (1, 2, 3, 4, 6):
        return {}
    k = GF(3**r)
    pos = {x: j for j, x in enumerate(ordered_field(k))}
    return {
        (key[0], *(pos[t] for t in key[1:])): degree
        for key, degree in labels_over(k).items()
    }


def paired_sextic(key):
    """Nonhyperelliptic two-and-six family. Geometric membership, over the key field."""
    if key[0] == 0:
        return key[1] == 1
    if key[0] != 1:
        return False
    i, j = key[1:]
    u = PolynomialRing(i.parent(), "u").gen()
    c = i ** (3 ** (i.parent().degree() - 1))
    first = u**2 * (1 - u) * (1 + u) ** 2 - c
    second = (1 - u) * (1 + u) ** 4 * ((1 - u - u**2 - u**3) * (1 + u - u**2)) ** 2 - j
    return first.gcd(second).degree() > 0


def profile(f, check=False):
    """Return a code and a guaranteed count in sixths.

    -1 no ordinary elliptic double for the selected four marks.
     0 no invariant witness, 1 exact invariant class.
     2/3 fixed here, 4/5 or 6/7 after a double.
    Odd codes >=3 certify all zeros triple. Codes 6/7 use four branch
    marks and a nonhyperelliptic source.
    """
    if f is None:
        return -1, 0
    count, distinct = fixed_descendant(f)
    b = (int(f.degree()) - 3) // 2
    assert b in (3, 6)
    if count < 0:
        code = int(count == -2)
    else:
        code = 2 + count + int(3 * distinct == 2 * b)
    if check or code > 0:
        assert f.is_squarefree()
        if code < 4:
            assert tango_count(f) + maximal_lines(f) == code
        else:
            assert not tango_count(f)
    return code, distinct * (6 // b)


def orbits(n, k, perms):
    """One k-subset per orbit with its geometric weight."""
    seen = set()
    for I in combinations(range(n), k):
        if I in seen:
            continue
        O = {I}
        stack = [I]
        while stack:
            A = stack.pop()
            for p in perms:
                J = tuple(sorted(p[i] for i in A))
                if J not in O:
                    O.add(J)
                    stack.append(J)
        seen.update(O)
        yield I, len(O)


def frobenius(pts, q):
    return [pts.index(None if t is None else t**q) for t in pts]


def double_orbits(vals, swapped, power):
    n = int(vals[0].parent().degree())
    if not all(v.is_square() for v in vals):
        n *= 2
    K = ring(n).base_ring()
    pts = []
    for a in vals:
        t = K(a).sqrt()
        pts.extend(sorted([t, -t], key=field_digits))
    # At return, swapping the two points inverts the quotient coordinate.
    p = [pts.index(t ** (-power if swapped else power)) for t in pts]
    return pts, orbits(8, 4, [p, [i ^ 1 for i in range(8)]])


def fixed_zeros(f):
    """Projective fixed lines on the genus-two base, encoded by their zero."""
    t = f.parent().gen()
    n = int(f.base_ring().degree())
    if not f[5] and f[2]:
        yield (None,)
    # If h=(b*x+c) dx/y has zero z, b^2=f_4-z f_5.
    for p, _ in ((f[4] - t * f[5]) * t**3 - f[2] * t + f[1]).factor():
        d = int(p.degree())
        R = ring(n * d)
        z = R(p).any_root()
        K = R.base_ring()
        if K(f[4]) != z * K(f[5]):
            yield tuple(z ** (3 ** (i * n)) for i in range(d))


def descendant_zeros(orbits, n, a, b):
    """Pull the zeros to t^2=(x-a)/(x-b), one per orbit over F_(3^n)."""
    for orbit in orbits:
        if orbit[0] is None:
            yield -ring(n).base_ring()(ratio(None, a, b))
            continue
        r = int(orbit[0].parent().degree())
        K = ring(lcm(n, r)).base_ring()
        x, y = (None if i is None else K(i) for i in [a, b])
        for z in orbit[: gcd(len(orbit), n // (r // len(orbit)))]:
            yield -ratio(K(z), x, y)


def double_steps(pts, perm, q):
    """First double, then a cubic. Preserve the mark order for saved witnesses."""
    for I, m in orbits(6, 2, [perm]):
        F, vals = double(pts, I)
        a = I[0]
        for _ in range(m):
            a = perm[a]
        assert a in I
        top, subsets = double_orbits(vals, a != I[0], q**m)
        yield I, m, F, top, subsets


def compare_last_doubles(record, f, pts):
    """Only revisit double steps when the exchanged differences lost zeros."""
    if record["sixths"] == 4:
        return 0
    best = 0
    if record["cyclic_step"]["sixths"] == 2:
        n = shifted_pairs(genus_two_key(f))
        record["examples"].append(["translate", n])
        best = 3 * n
    for ex in tuple(record["examples"]):
        if ex[0] != "32" or ex[3] <= ex[4]:
            continue
        F = cubic(pts, ex[1])
        num, good, cross = direct_mixed(F, compare=True)
        assert (num, good) == tuple(ex[3:5])
        record["examples"].append(["32T", ex[1], cross])
        best = max(best, 6 * cross)
    return best


def add_cubics(record, f, pts=None, marks=None, check=False):
    """Complete the imprimitive degree-six existence test, in either order."""
    if "cubic_step" in record:
        return record
    if "CD" not in record or "cyclic_step" not in record:
        raise ValueError("use --add-mixed before --add-cubics on an older batch")
    if marks is None:
        pts, _ = split(f)
        q = int(f.base_ring().order())
        marks = (
            (I, m, top) for I, m, _, top, _ in double_steps(pts, frobenius(pts, q), q)
        )
    # C = cubic first. Codes 4..7 after DC use a further double, degree 12.
    earlier = bool(
        record["paired"]
        or record["cyclic_step"]["sixths"]
        or record["CD"]["mixed"]
        or any(int(v) >= 1 for v in record["C"])
        or any(1 <= int(v) <= 3 for v in record["DC"])
    )
    nonhyp = lifted = 0
    lines = tuple(fixed_zeros(f))
    # The direct branch test finds every hyperelliptic source with a class.
    # Compare scores on those sources to the aligned pairs in their triples.
    known = {}
    for ex in record["examples"]:
        if ex[0] == "23" and ex[-1] in (2, 3):
            known.setdefault(tuple(ex[1]), set()).add(ex[-1])
    for I, m, top in marks:
        base = descendant_zeros(
            lines, int(top[0].parent().degree()), pts[I[0]], pts[I[1]]
        )
        found = set(cubic_witnesses(top, base=base, hyper=check or I in known))
        if check:
            # Construct the trace lines anew on this double. Use all splits
            # and the polar equations, including for every discarded split.
            brute = set(cubic_witnesses(top, check=True))

            def profile_set(witnesses):
                return {
                    (kind, len(J), hyp, a, b, c) for kind, J, hyp, a, b, c in witnesses
                }

            assert profile_set(found) == profile_set(brute), (I, found, brute)
        codes = set()
        for kind, J, hyp, a, b, c in sorted(found):
            record["examples"].append(["23T", I, m, kind, J, hyp, a, b, c])
            if hyp:
                lifted = max(lifted, a, b, c)
                codes.add(2 + int(b == 24))
            else:
                nonhyp = max(nonhyp, a, b, c)
        assert codes == known.get(I, set()), (I, codes, known)
        record["steps"] += 1
    assert not record["paired"] or nonhyp == 24
    other = compare_last_doubles(record, f, pts)
    best = max(nonhyp, lifted, other)
    record["cubic_step"] = {
        "nonhyperelliptic": nonhyp,
        "hyperelliptic": lifted,
        "other_pairs": other,
        "gain": bool(best == 24 and record["sixths"] < 4),
        "first": bool(nonhyp and not earlier),
    }
    record["imprimitive"] = bool(earlier or nonhyp)
    record["thirty_sixths"] = max(best, 6 * record["sixths"])
    record["sixths"] = record["thirty_sixths"] // 6
    return record


def add_mixed(record, f, pts=None, perm=None, check=False):
    """Add the 4+6 doubles over every hyperelliptic cubic to a basic record."""
    if "CD" in record:
        return record
    if pts is None:
        pts, _ = split(f)
        perm = frobenius(pts, int(f.base_ring().order()))
    mixed = good = 0
    for I, m in orbits(6, 4, [perm]):
        F = cubic(pts, I)
        if F is None:
            continue
        count, full = mixed_doubles(F)
        if check:
            assert direct_mixed(F) == (count, full)
        if count:
            record["examples"].append(["32", I, m, count, full])
            mixed += m * count
            good += m * full
        record["steps"] += 1
    record["CD"] = {
        "mixed": mixed,
        "good": good,
        "gain": bool(good and record["sixths"] < 4),
    }
    if mixed:
        record["sixths"] = max(record["sixths"], 4 if good else 2)
    return record


def add_cyclic(record, key, check=False):
    """Test new pairs on doubles of the cyclic cubics, after the mixed step."""
    if "cyclic_step" not in record:
        score, method = cyclic_doubles(key, check)
        assert bool(method == "cyclic") == bool(record["cyclic"])
        record["cyclic_step"] = {
            "sixths": score,
            "method": method,
            "gain": bool(score == 4 and record["sixths"] < 4),
        }
        record["sixths"] = max(score, record["sixths"])
    return record


def extend_batch(source, path, cubics=False):
    """Resume a second pass over earlier records without repeating the first pass."""
    if source.resolve() == path.resolve():
        raise ValueError("use a separate output for the extended records")
    done = set()
    for rec in records(path):
        if "CD" not in rec or "cyclic_step" not in rec:
            raise ValueError("use a fresh output or resume a mixed pass")
        if cubics != ("cubic_step" in rec):
            raise ValueError("resume only the same stage in this output")
        done.add((rec["r"], tuple(rec["key"])))
    fields = {}
    tic = perf_counter()
    count = gains = 0
    with path.open("a") as out:
        for record in records(source):
            r = record["r"]
            key = r, tuple(record["key"])
            if key in done:
                continue
            if r not in fields:
                fields[r] = ordered_field(GF(3**r))
            f = ring(r)([fields[r][i] for i in record["poly"]])
            previous = record["sixths"]
            if cubics:
                add_cubics(record, f)
            else:
                add_mixed(record, f)
                rank, *indices = record["key"]
                geom = (rank, *(fields[r][i] for i in indices))
                add_cyclic(record, geom)
            gains += int(previous < 4 and record["sixths"] == 4)
            print(json.dumps(record, separators=(",", ":")), file=out, flush=True)
            count += 1
            done.add(key)
            if count % 250 == 0:
                print(
                    len(done),
                    "records",
                    gains,
                    "new maxima",
                    round(perf_counter() - tic, 2),
                    "seconds",
                    flush=True,
                )
    print("complete", len(done), gains, "new maxima", round(perf_counter() - tic, 2))


def certificates(f, check=False):
    """Return the lower bound, census and branch choices for one input."""
    key = genus_two_key(f)
    bridge = certified_degree(key)
    cyclic = bool(key[0] == 2 and key[1] - key[2] + key[3] == 1)
    paired = paired_sextic(key)
    best = 4 if bridge or cyclic or paired else 0
    pts, n = split(f)
    q = int(f.base_ring().order())
    p = frobenius(pts, q)
    C = Counter()
    D = Counter()
    DC = Counter()
    examples = []
    steps = 0
    for I, m in orbits(6, 4, [p]):
        F = cubic(pts, I)
        v, score = profile(F, check)
        best = max(best, score)
        C[v] += m
        if v > 0:
            examples.append(["3", I, m, v])
        steps += 1
    marks = []
    for I, m, F, top, subsets in double_steps(pts, p, q):
        marks.append((I, m, top))
        lines = int(maximal_lines(F))
        D[lines] += m
        if lines:
            best = max(best, 3)
            examples.append(["2", I, m, lines])
        for J, h in subsets:
            v, score = cubic_profile(top, J, check)
            best = max(best, score)
            DC[v] += m * h
            if v > 0:
                examples.append(["23", I, J, m * h, v])
            steps += 1
    assert sum(C.values()) == sum(D.values()) == 15 and sum(DC.values()) == 1050
    record = {
        "sixths": best,
        "bridge": bridge,
        "cyclic": cyclic,
        "ext": n,
        "C": C,
        "D": D,
        "DC": DC,
        "paired": paired,
        "examples": examples,
        "steps": steps,
    }
    add_mixed(record, f, pts, p, check)
    add_cyclic(record, key, check)
    return add_cubics(record, f, pts, marks, check)


def records(path):
    fields, bridges = {}, {}
    if path.exists():
        with path.open() as old:
            for line in old:
                d = json.loads(line)
                if "paired" not in d:
                    # Older complete records predate the two-and-six family.
                    r = d["r"]
                    if r not in fields:
                        fields[r] = ordered_field(GF(3**r))
                    rank, *digits = d["key"]
                    key = (rank, *(fields[r][i] for i in digits))
                    d["paired"] = paired_sextic(key)
                    if d["paired"]:
                        d["sixths"] = 4
                if not d["bridge"]:
                    # Historical batches used a smaller set of common covers.
                    r = d["r"]
                    if r not in bridges:
                        bridges[r] = encoded_bridges(r)
                    degree = bridges[r].get(tuple(d["key"]))
                    if degree:
                        d["bridge"] = degree
                        d["sixths"] = 4
                        if "thirty_sixths" in d:
                            d["thirty_sixths"] = 24
                yield d


def run(path, degrees, ranks):
    done = set()
    for d in records(path):
        if "CD" not in d or "cyclic_step" not in d:
            raise ValueError("extend the older file with --add-mixed before resuming")
        if "cubic_step" not in d:
            raise ValueError("extend with --add-cubics before resuming")
        done.add((d["r"], tuple(d["key"])))
    tic = perf_counter()
    print(path, "resuming", len(done), flush=True)
    with path.open("a") as out:
        count = steps = 0
        for r in degrees:
            if r <= 0:
                raise ValueError("use positive field degrees")
            ids = {a: i for i, a in enumerate(ordered_field(GF(3**r)))}
            for digits, key in moduli_representatives(r, ranks):
                if (r, digits) in done:
                    continue
                f = model_from_key(key)
                result = certificates(f, check=count < 3)
                # Record the actual chart, including the choice of twist.
                record = dict(
                    r=r, key=digits, poly=[ids[a] for a in f.list()], **result
                )
                print(json.dumps(record, separators=(",", ":")), file=out, flush=True)
                steps += result["steps"]
                done.add((r, digits))
                count += 1
                if count % 100 == 0:
                    print(
                        len(done),
                        steps,
                        "steps",
                        round(perf_counter() - tic, 2),
                        "seconds",
                        flush=True,
                    )
    print("complete", len(done), round(perf_counter() - tic, 2))


def report(path):
    if not path.exists():
        raise FileNotFoundError(path)
    totals = {}
    for d in records(path):
        c = totals.setdefault((d["r"], d["key"][0]), Counter())
        c["curves"] += 1
        c["bridge"] += int(bool(d["bridge"]))
        c["cyclic"] += int(d["cyclic"])
        c["paired"] += int(d["paired"])
        cd = d.get("CD", {})
        c["mixed_checked"] += int(bool(cd))
        c["mixed"] += int(bool(cd.get("mixed")))
        c["mixed_gain"] += int(cd.get("gain", False))
        cyc = d.get("cyclic_step", {})
        c["cyclic_checked"] += int(bool(cyc))
        c["cyclic_gain"] += int(cyc.get("gain", False))
        nh = d.get("cubic_step", {})
        c["cubics_checked"] += int(bool(nh))
        c["cubics_gain"] += int(nh.get("gain", False))
        c["first"] += int(nh.get("first", False))
        c["imprimitive"] += int(d.get("imprimitive", False))
        c["weighted"] += int(
            bool(nh.get("nonhyperelliptic"))
            or bool(d["bridge"] or d["cyclic"] or d["paired"] or cd.get("mixed"))
            or bool(cyc.get("sixths"))
            or any(int(v) >= 1 for typ in ("C", "DC") for v in d[typ])
        )
        c["full"] += int(d["sixths"] == 4)
        c["half_or_more"] += int(d["sixths"] >= 3)
    print(
        "degree rank curves bridge cyclic paired mixed_checked mixed mixed_gain cyclic_checked cyclic_gain cubics_checked cubics_gain first imprimitive weighted full half_or_more"
    )
    for group, c in sorted(totals.items()):
        print(
            *group,
            *(
                c[s]
                for s in (
                    "curves",
                    "bridge",
                    "cyclic",
                    "paired",
                    "mixed_checked",
                    "mixed",
                    "mixed_gain",
                    "cyclic_checked",
                    "cyclic_gain",
                    "cubics_checked",
                    "cubics_gain",
                    "first",
                    "imprimitive",
                    "weighted",
                    "full",
                    "half_or_more",
                )
            ),
        )


def mixed_pair_counts(A, B, U):
    """Counts for the two other orbits of differences on a mixed 4+6 split."""
    P2 = (
        U[2] * A * A - U.derivative() * A * A.derivative() + U * A.derivative() ** 2
    ) / A[2]

    def count(Q, marks, degree):
        assert Q and Q.degree() <= 6 and not Q.derivative()
        n = sum(int(p.degree()) * (1 + int(bool(marks % p))) for p, _ in Q.factor())
        return n + ((1 + int(marks.degree() == degree)) if Q.degree() < 6 else 0)

    return count(P2 - U * A, B, 6), count(P2 - A[2] * B, A, 4)


def direct_mixed(f, details=False, compare=False):
    """Independently test all 210 four-and-six partitions as binary forms."""
    pts, n = split(f)
    line = ring(n)
    k = line.base_ring()
    x = line.gen()
    F = line(f)
    num = good = cross = 0
    indices = (1, 2, 4, 5)
    for I in combinations(range(10), 4):
        A = line.one()
        for i in I:
            if pts[i] is not None:
                A *= x - pts[i]
        if not A[2]:
            continue
        B = F // A
        M = matrix(
            k, [[A[i], A[i - 1], A[i - 2] if i > 1 else k.zero()] for i in indices]
        )
        try:
            q = M.solve_right(vector(k, [A[2] * B[i] for i in indices]))
        except ValueError:
            continue
        if q.is_zero() or q[1] ** 2 != q[0] * q[2]:
            continue
        U = line(list(q))
        C = A[2] * B - A * U
        assert C and not C.derivative()
        num += 1
        good += int(C[3] ** 2 != C[6] * C[0])
        if compare:
            cross = max(cross, *mixed_pair_counts(A, B, U))
        if details:
            print("partition", I, "square", U, "cube", C, flush=True)
    return (num, good, cross) if compare else (num, good)


def check_doubles(f, cap):
    # Compare every possible last hyperelliptic double on small models.
    code, _ = profile(f, check=True)
    d = int(f.base_ring().degree()) * lcm(*(int(p.degree()) for p, e in f.factor()))
    if d > cap:
        return None
    pts, _ = split(f)
    tops = Counter()
    for I in combinations(range(len(pts)), 2):
        G, _ = double(pts, I)
        tops[int(tango_count(G)) + int(maximal_lines(G))] += 1
    n = len(pts) * (len(pts) - 1) // 2
    expected = (
        Counter({code: n})
        if code < 4
        else (Counter({0: n - 1, code - 2: 1}) if code < 6 else Counter({0: n}))
    )
    assert expected == tops, (code, expected, tops, f)
    return code


def check():
    assert check_projections(1) == 10 and check_projections(2) == 980
    print("checked cyclic cubic conics and planes")
    scores = Counter()
    for g0 in (4, 7):
        R = PolynomialRing(GF(3), "x")
        rand = Random(914 + g0)
        degree = 2 * g0 + 1
        for j in range(3000):
            f = R([rand.randrange(3) for _ in range(degree)] + [1])
            if not f.is_squarefree():
                continue
            code, _ = profile(f, check=True)
            if scores[g0, code] > (2 if code < 2 else 1):
                continue
            if check_doubles(f, 12) is not None:
                scores[g0, code] += 1
    print("checked every double on", scores)
    naive = Counter()
    full = 0
    for digits, key in moduli_representatives(1):
        f = model_from_key(key)
        pts, _n = split(f)
        small = certificates(f, check=True)
        assert small["cyclic_step"]["sixths"] == cyclic_doubles(key)[0]
        full += int(small["sixths"] == 4)
        A, B, C = Counter(), Counter(), Counter()
        for I in combinations(range(6), 4):
            F = cubic(pts, I)
            A[profile(F, check=True)[0]] += 1
        for I in combinations(range(6), 2):
            F, _vals = double(pts, I)
            B[int(maximal_lines(F))] += 1
            top, _ = split(F)
            for J in combinations(range(8), 4):
                G = cubic(top, J)
                C[profile(G, check=True)[0]] += 1
        assert A == small["C"] and B == small["D"] and C == small["DC"], (
            key,
            A,
            B,
            C,
            small,
        )
        naive.update(C)
    assert naive == Counter({0: 27826, -1: 294, 3: 146, 7: 49, 5: 31, 2: 4})
    assert full == 21
    x = PolynomialRing(GF(3), "x").gen()
    c5 = x**5 + 1
    assert genus_two_key(c5) == (0, 0)
    cert = certificates(c5)
    assert cert["bridge"] == 15 and not cert["imprimitive"]
    assert cert["thirty_sixths"] == 24
    assert encoded_bridges(1)[(2, 2, 1, 1)] == 16
    assert len(encoded_bridges(1)) == 6
    print("exhaustive F3", naive, full, "maxima")
    for r in range(1, 6):
        k = GF(3**r)
        x = PolynomialRing(k, "x").gen()
        for a in k:
            b = 1 - a
            if a * b * (a - b):
                f = x * (x + 1) * (-b * b * x**3 + b * x**2 + a * x - a * a)
                assert paired_sextic(genus_two_key(f))
    print("paired family checked through degree five")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--degrees", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument(
        "--ranks", nargs="+", type=int, choices=(0, 1, 2), default=[0, 1, 2]
    )
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--report", action="store_true")
    stages = parser.add_mutually_exclusive_group()
    stages.add_argument(
        "--add-mixed",
        type=Path,
        help="extend earlier batch by mixed and cyclic-cubic doubles into --out",
    )
    stages.add_argument(
        "--add-cubics",
        type=Path,
        help="complete the imprimitive sextic test after the mixed pass into --out",
    )
    args = parser.parse_args()
    if args.check:
        check()
    elif not args.out:
        parser.error("supply --out outside the library")
    elif args.report:
        report(args.out)
    elif args.add_mixed:
        extend_batch(args.add_mixed, args.out)
    elif args.add_cubics:
        extend_batch(args.add_cubics, args.out, cubics=True)
    else:
        run(args.out, args.degrees, args.ranks)
