"""Regenerate the indexes and check the order of the papers."""
from build import ROOT, owner, papers, results, groups, path
import sys

index = ROOT/'Theorems/README.md'
pages = ['# Common étale covers', (
    'Each paper includes the statements and proofs in its folder. '
    'Appendices contain all preceding results used in the proofs, recursively. '
    'You can start with any paper. The order below is useful for reading several '
    'without repeating the appendices. The common cover problem remains open.'),
    '[Introduction](../README.md) · [Building the papers](../Books/README.md)']
headings = {1:'General results',4:'Fundamental groups and Jacobians',6:'Constructing maps',
            8:'Actions and deformations',10:'Exact differentials and low characteristics',
            12:'Applications to Roquette curves'}


def save(file, text):
    if '--check' in sys.argv:
        assert file.read_text() == text, file
    else:
        file.write_text(text)


files = {p for p in (ROOT/'Theorems').glob('*/*.md') if p.name!='README.md'}
assert files == {path(k) for k in owner}
for i, (slug, m) in enumerate(papers.items(),1):
    if i in headings:
        pages.append('## '+headings[i])
    keys = groups[slug]
    used = {u for k in keys for u in results[k].get('uses',[]) if owner[u]!=slug}
    prior = [v for v in papers if any(owner[k]==v for k in used)]
    assert all(list(papers).index(v) < i-1 for v in prior), slug
    pages.append(f"{i}. [{m['title']}]({slug}/README.md) · [PDF](../Papers/{slug}.pdf)")
    title = f"# {m['title']}"
    intro = f"[All papers](../README.md) · [PDF](../../Papers/{slug}.pdf)"
    guide = [title, intro, m['intro']]
    if prior:
        guide.append('The PDF includes the necessary proofs from '+
                     ', '.join(f"[{papers[v]['title']}](../{v}/README.md)" for v in prior)+'.')
    for section, entries in m['chapters'].items():
        guide.append('## ' + section)
        rows = []
        for k in entries:
            r = results[k]
            tag = ' · computation' if r.get('computation') else ''
            rows.append(f"- [{r['title']}]({k}.md){tag}")
        guide.append('\n'.join(rows))
    save(ROOT/'Theorems'/slug/'README.md','\n\n'.join(guide)+'\n')
save(index,'\n\n'.join(pages)+'\n')
