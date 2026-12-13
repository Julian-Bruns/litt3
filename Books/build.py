"""Build the papers from the theorem and proof pairs using Python 3 and Tectonic."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = ROOT / 'tmp/pdfs'
OUT = ROOT / 'Papers'
data = json.loads((HERE / 'catalog.json').read_text())
papers, results = data['volumes'], data['results']
groups = {v: [k for chapter in p['chapters'].values() for k in chapter]
          for v, p in papers.items()}
owner = {k: v for v, keys in groups.items() for k in keys}
assert len(owner) == sum(map(len, groups.values())) == len(results)
assert set(owner) == set(results)
ids = {k: 'r' + str(i) for i, k in enumerate(owner, 1)}


def path(k, proof=False):
    return ROOT / ('Proofs' if proof else 'Theorems') / owner[k] / (k + '.md')


def closure(keys):
    seen = set()
    order = []
    def visit(k):
        if k not in seen:
            seen.add(k)
            for x in results[k].get('uses', []):
                visit(x)
            order.append(k)
    for k in keys:
        visit(k)
    return order


escapes = {c: '\\' + c for c in '#$%&_{}'}
escapes.update({'\\': r'\textbackslash{}', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'})
escapes.update({c: '$'+c+'$' for c in '≥≤→↦≠∘≅∈∞⋊∑⟨⟩ℓ⊗∏∖≡⋯′αβγδφψτλζξημρσ'})
escapes.update({'⁴': '$^4$', '⁸': '$^8$', '′': "$^{\\prime}$"})
translate = str.maketrans(escapes)
def escape(s):
    return s.translate(translate)


def code(s):
    return r'\texttt{' + escape(s).replace(r'\_', r'\_\allowbreak{}').replace('/',r'/\allowbreak{}') + '}'


def math(s):
    s = ' '.join(s.split())
    s = re.sub(r'(?<!\\)([#%])', r'\\\1', s)
    s = re.sub(r'\\tag\{([^}]+)\}', r'\\qquad\\mathrm{(\1)}', s)
    s = s.replace('{split}', '{aligned}')
    s = re.sub(r'([_^])(\\math(?:bf|cal)\s*\w)',r'\1{\2}',s)
    s = re.sub(r'\\\\\s*(?=\[[xw]\^)',r'\\\\{}',s)
    s = s.replace(r'\operatorname{P\Gamma L}',r'\mathrm{P}\Gamma\mathrm{L}')
    s = s.replace(r'\setminus',r'\mathbin{\backslash}')
    return s


# Protect formulae before looking for text markup, especially separators in tables.
tokens = re.compile(r'\x60{3}[^\n]*\n(.*?)\x60{3}|(?<!\\)\\\[(.*?)\\\]|'
                    r'(?<!\\)\\\((.*?)\\\)|\x60([^\x60\n]+)\x60|(?<!\\)\$(.+?)\$', re.S)
slot = re.compile(r'(@@X\d+@@)')
markup = re.compile(r'(\[[^\]\n]*?\]\([^\s)]*\)|\*\*.+?\*\*|(?<!\w)\*[^*]+?\*(?!\w)|@@X\d+@@)')


def listing(s):
    out = [r'\par\begingroup\fontsize{7.5}{9}\selectfont\ttfamily\parskip=0pt\relax']
    for line in s.expandtabs(4).splitlines():
        # Keep indentation and allow long comments to wrap.
        if not line.strip():
            out.append(r'\vspace{3pt}')
            continue
        chunks = [line[i:i+99] for i in range(0,len(line),99)]
        for i, part in enumerate(chunks):
            out.append(r'\noindent ' + (r'\(\hookrightarrow\)' if i else '')
                       + escape(part).replace(' ',r'\ ') + r'\par')
    return '\n'.join(out + [r'\endgroup'])


class Article:
    def __init__(self, slug):
        self.slug = slug
        self.meta = papers[slug]
        self.primary = groups[slug]
        self.support = [k for k in closure(self.primary) if k not in self.primary]
        self.included = set(self.primary + self.support)
        self.programs = set()
        self.current = ''
        self.values = {}

    def protect(self, match):
        fence, block, inline, verb, dollar = match.groups()
        key = '@@X%d@@' % len(self.values)
        if fence is not None:
            value = listing(fence)
        elif block is not None:
            value = r'\formula{' + math(block) + '}'
        elif verb is not None:
            value = code(verb.replace('Proofs/'+owner[self.current]+'/', '') if self.current else verb)
        else:
            value = '$' + math(inline or dollar) + '$'
        self.values[key] = value
        return ('\n\n'+key+'\n\n') if fence is not None or block is not None else key

    def inline(self, s):
        out = []
        for i, t in enumerate(markup.split(s)):
            if not i % 2:
                out.append(escape(t))
            elif t.startswith('@@'):
                out.append(self.values[t])
            elif t.startswith('['):
                label, url = t[1:-1].split('](',1)
                title = self.inline(label)
                filename = Path(url.split('#')[0])
                k = filename.stem
                if filename.suffix in ('.sage','.py'):
                    self.programs.add(filename.name)
                if k == self.current and re.match(r'^(?:Proof|Statement|Back to|Theorem)', label, re.I):
                    continue
                if k in self.included and k != self.current:
                    title += r'~(\ref{'+ids[k]+'})'
                elif url.startswith(('https://','http://')) and '.md' not in url and '/Julian-Bruns/litt3/' not in url:
                    title = r'\href{' + url.replace('%',r'\%').replace('#',r'\#') + '}{'+title+'}'
                out.append(title)
            elif t.startswith('**'):
                out.append(r'\textbf{' + self.inline(t[2:-2]) + '}')
            else:
                out.append(r'\emph{' + self.inline(t[1:-1]) + '}')
        return ''.join(out)

    def table(self, rows):
        cells = [[self.inline(x.strip()) for x in row.strip().strip('|').split('|')]
                 for row in rows if not re.fullmatch(r'[\s:|-]+',row)]
        width = max(map(len, cells))
        out = []
        columns = 'l'*width
        if width == 2 and max(len(r[-1]) for r in cells)>125:
            columns = r'lp{.64\linewidth}'
        for j in range(1,len(cells),22):
            body = [r'\par\smallskip\noindent\hbox to\linewidth{\hfil\fitbox{\small\begin{tabular}{@{}'
                    + columns + r'@{}}\toprule']
            for i, row in enumerate([cells[0]] + cells[j:j+22]):
                body.append(' & '.join(row)+r'\\'+(r'\midrule' if not i else ''))
            out.append('\n'.join(body + [r'\bottomrule\end{tabular}}\hfil}\par\smallskip']))
        return '\n'.join(out)

    def text(self, s):
        s = re.sub(r'^\s*# [^\n]+\n', '',s, count=1)
        s = re.sub(r'(?m)^Version\s+\d+\.?\s*', '',s)
        s = re.sub(r'\[(?:Proof(?: [^\]]*)?|Statement|Back to statement)\]\((?:[^)]*/)?'
                   +re.escape(self.current)+r'\.md[^)]*\)\.?', '',s,flags=re.I)
        s = s.replace('From this proof directory, use', 'For the calculation below, use')
        s = re.sub(r'(?m)^\s*·\s*\[.*?\]\(.*?\)\s*$', '',s)
        s = re.sub(r'\(version \d+ dated [^)]+\)\. ?', '', s)
        s = re.sub(r'For the earlier extension approach .*?\.md\)\. ?', '', s)
        s = re.sub(r',\nalso recorded in the \[canonical local constraints\].*?\.md\)', '', s)
        s = re.sub(r' · \[(?:Fine-level path argument|Local genus and supersingular count)\].*?\.md\)', '', s)
        s = s.replace('the linked local test', 'the local inertia criterion')
        s = s.replace('## Replay', '## Computation')
        s = tokens.sub(self.protect, s)
        s = re.sub(r'\[[^\]\n]*\n[^\]]*\]\([^\s)]*\)',lambda m:' '.join(m[0].split()),s)
        lines = s.splitlines()
        out = []
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            i += 1
            if line.startswith('|') and line.endswith('|'):
                rows = [line]
                while i < len(lines) and lines[i].lstrip().startswith('|'):
                    rows.append(lines[i].strip())
                    i += 1
                out.append(self.table(rows))
                continue
            if not line:
                if out and out[-1]:
                    out.append('')
                continue
            if line in ('.','·','---','***'):
                continue
            h = re.match(r'^#{1,6}\s+(.*)',line)
            bullet = re.match(r'^([-*+]|\d+[.)])\s+(.*)',line)
            if h:
                title = h[1].rstrip('.')
                if title.lower() not in ('proof','statement','theorem','proofs'):
                    out.append(r'\minor{'+self.inline(title)+'}')
            elif bullet:
                label = r'$\bullet$' if len(bullet[1]) == 1 else bullet[1]
                out.append(r'\bulletrow{'+label+'}'+self.inline(bullet[2]))
            else:
                out.append(self.inline(line.removeprefix('> ')))
        return '\n'.join(out).strip()

    def item(self, k):
        self.current = k
        entry = results[k]
        env = ('calculation' if entry.get('computation') else
               'result' if k in self.meta['start'] else 'criterion')
        related = entry.get('uses', [])
        statement = self.text(path(k).read_text())
        proof = self.text(path(k,True).read_text())
        lines = ['% ' + k, r'\needspace{7\baselineskip}',
                 r'\begin{'+env+r'}\label{'+ids[k]+'}',
                 r'\pdfbookmark[2]{'+dict(result='Theorem',criterion='Proposition',calculation='Computation')[env]
                 + r' \theresult}{b'+ids[k]+'}', statement, r'\end{'+env+'}',
                 r'\begin{proof}']
        # Numbered references in the text take precedence over a list of prerequisites.
        related = [x for x in related if r'\ref{'+ids[x]+'}' not in proof+statement]
        if related:
            lines.append(r'\hfill{\footnotesize\textit{Uses }'+', '.join(
                r'\ref{'+ids[x]+'}' for x in related)+r'.}\par\nopagebreak')
        lines.extend([proof, r'\end{proof}'])
        for support in entry.get('support', []):
            if support.endswith(('.py','.sage')):
                self.programs.add(support)
            else:
                s = (path(k,True).parent/support).read_text()
                lines += [r'\minor{'+self.inline(s.splitlines()[0][2:])+'}',self.text(s)]
        return '\n'.join(lines)

    def render(self):
        title = escape(self.meta['title'])
        lines = [(HERE/'volume.tex').read_text(), r'\title{'+title+'}',
                 r'\hypersetup{pdftitle={'+title+'}}', r'\begin{abstract}',
                 escape(self.meta['intro']), r'\end{abstract}', r'\maketitle',
                 r'\tableofcontents', r'\section*{Introduction}',
                 (HERE/'notation.tex').read_text()]
        def ref(m):
            k = self.meta['start'][int(m[1])-1]
            return r'\ref{'+ids[k]+'}'
        lines.append(re.sub(r'@(\d+)',ref,self.meta['introduction']))
        for heading, ks in self.meta['chapters'].items():
            lines.append(r'\section{'+escape(heading)+'}')
            lines.extend(self.item(k) for k in ks)
        if self.support or self.programs:
            lines.append(r'\clearpage\appendix')
        if self.support:
            for v, m in papers.items():
                ks = [k for k in self.support if owner[k]==v]
                if not ks:
                    continue
                lines.append(r'\section{'+escape(m['title'])+'}')
                lines.extend(self.item(k) for k in ks)
        if self.programs:
            lines.append(r'\section{Computational details}')
            # The auxiliary modules are part of the mathematical certificates.
            files = {f.name:f for f in (ROOT/'Proofs').glob('*/*') if f.suffix in ('.sage','.py')}
            programs = set(self.programs)
            while True:
                older = programs.copy()
                for f in older:
                    for m in re.findall(r'(?:from|import)\s+([a-zA-Z0-9_]+)', files[f].read_text()):
                        if m+'.py' in files:
                            programs.add(m+'.py')
                if programs == older:
                    break
            for name in sorted(programs):
                lines.append(r'\minor{'+code(name)+'}')
                lines.append(listing(files[name].read_text()))
        lines.append(r'\end{document}')
        return '\n\n'.join(lines)+'\n'


def bundle():
    archive = OUT/'common-etale-covers.zip'
    with zipfile.ZipFile(archive, 'w') as z:
        for slug in papers:
            info = zipfile.ZipInfo(slug + '.pdf')
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, (OUT/info.filename).read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('subjects',nargs='*')
    parser.add_argument('--tex-only',action='store_true')
    args = parser.parse_args()
    WORK.mkdir(exist_ok=True,parents=True)
    OUT.mkdir(exist_ok=True,parents=True)
    failed = []
    for slug in args.subjects or papers:
        article = Article(slug)
        tex = WORK/(slug+'.tex')
        tex.write_text(article.render())
        print(slug,len(article.primary),'+',len(article.support),flush=True)
        if args.tex_only:
            continue
        run = subprocess.run(['tectonic','--keep-logs',tex.name],cwd=WORK,
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,
                             env={**os.environ,'SOURCE_DATE_EPOCH':'1796083200'})
        (WORK/(slug+'.out.txt')).write_text(run.stdout)
        if run.returncode:
            print(run.stdout[-700:],flush=True)
            failed.append(slug)
        else:
            (WORK/(slug+'.pdf')).replace(OUT/(slug+'.pdf'))
    if not failed and not args.tex_only and all((OUT/(slug+'.pdf')).is_file() for slug in papers):
        bundle()
    if failed:
        sys.exit('Failed to typeset '+', '.join(failed))

if __name__ == '__main__':
    main()
