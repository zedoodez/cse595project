"""Convert report/report.md into an ACL-format LaTeX paper (report/acl/report.tex).

Build the PDF from report/acl/:  tectonic report.tex   (or pdflatex report.tex)
Sections or tables listed in APPX are moved to the appendix to keep the main text within the page limit.
"""
import re

SRC, OUT = 'report/report.md', 'report/acl/report.tex'
AUTHORS = [('Yufeng Zeng', 'University of Michigan'), ('Hanyun Cui', 'University of Michigan'), ('Ze Dong', 'University of Michigan')]
TEAM = 'Team 18'
# headings (exact text after the number) whose whole subsection goes to the appendix
APPX = set()
# (heading, k): the k-th table (0-based) under that heading goes to the appendix
APPX_TAB = {('RQ1: judging from the full conversation', 1), ('RQ1: judging from the full conversation', 2),
            ('RQ1: judging from the full conversation', 3),
            ('RQ2: judging from a model-written memory', 1), ('RQ2: judging from a model-written memory', 2),
            ('RQ2: judging from a model-written memory', 3),
            ('What goes wrong in the memory', 1),
            ('RQ3: fine-tuning the memory writer', 1), ('RQ3: fine-tuning the memory writer', 2),
            ('Recommendation answers', 0)}
APPX_FIG = {'fig/lora_peer.png', 'fig/lora_testlong.png', 'fig/robust_qwen3-8b.png'}


def esc(t):
    t = t.replace('\\', r'\textbackslash{}')
    for a, b in (('&', r'\&'), ('%', r'\%'), ('$', r'\$'), ('#', r'\#'), ('_', r'\_'), ('{', r'\{'), ('}', r'\}'),
                 ('~', r'\textasciitilde{}'), ('^', r'\textasciicircum{}')):
        t = t.replace(a, b)
    return t.replace(r'\textbackslash\{\}', r'\textbackslash{}')


def inline(t):
    parts = re.split(r'(`[^`]*`)', t)
    o = []
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p) > 1:
            o.append(r'\texttt{' + esc(p[1:-1]) + '}')
        else:
            p = esc(p)
            p = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', p)
            p = re.sub(r'(https?://[^\s)]+[^\s).,;])', lambda m: r'\url{' + m.group(1).replace(r'\_', '_').replace(r'\#', '#') + '}', p)
            p = re.sub(r'"([^"]+)"', r"``\1''", p)
            o.append(p.replace('–', '--').replace('—', '---'))
    return ''.join(o)


def table(rows, wide):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\|[-|\s]+\|$', r.strip())]
    n = max(len(r) for r in cells)
    spec = 'l' + 'r' * (n - 1) if all(re.match(r'^[\d.–\- /()%]*$', r[-1] or '0') for r in cells[1:]) else 'l' * n
    if wide:
        spec = 'p{3.2cm}' + spec[1:] if n > 3 else spec
    L = [r'\begin{tabular}{' + spec + '}', r'\toprule']
    for i, r in enumerate(cells):
        r = r + [''] * (n - len(r))
        f = (lambda c: r'\textbf{' + inline(c) + '}') if i == 0 else inline
        L.append(' & '.join(f(c) for c in r) + r' \\')
        if i == 0:
            L.append(r'\midrule')
    L.append(r'\bottomrule')
    L.append(r'\end{tabular}')
    return n, '\n'.join(L)


def float_table(rows, cap):
    n, tab = table(rows, False)
    longest = max(len(r) for r in rows)
    wide = n >= 5 or longest > 75
    env = 'table*' if wide else 'table'
    width = r'\textwidth' if wide else r'\columnwidth'
    if wide:
        n, tab = table(rows, n > 6 and longest > 140)
    cap = r'\caption{' + inline(cap) + '}\n' if cap else ''
    return (f'\\begin{{{env}}}[t]\n\\centering\\small\n{cap}\\resizebox{{{width}}}{{!}}{{%\n{tab}}}\n\\end{{{env}}}\n')


def convert(md):
    lines = md.split('\n')
    title = lines[0].lstrip('# ').strip()
    body, appx = [], []
    cur = body
    sec, ntab = '', 0
    i = 0
    para = []
    in_appx_sec = False
    abstract = []
    mode = None

    def flush():
        if para:
            tgt = abstract if mode == 'abs' else cur
            tgt.append(inline(' '.join(x.strip() for x in para)) + '\n')
            para.clear()

    while i < len(lines):
        l = lines[i]
        if i < 3:
            i += 1
            continue
        m = re.match(r'^(#{2,3}) (.*)$', l)
        if m:
            flush()
            lvl, h = len(m.group(1)), m.group(2).strip()
            if h == 'Abstract':
                mode = 'abs'
            elif h == 'References':
                mode = 'refs'
                cur = body
                body.append('\\section*{References}\\label{refs}\n\\begin{small}\n')
            elif h.startswith('Appendix'):
                if mode == 'refs':
                    body.append('\\end{small}\n')
                mode = 'appx'
                cur = appx
                appx.append(r'\section{' + inline(re.sub(r'^Appendix [A-Z]: ', '', h)) + '}\n')
            else:
                if mode == 'abs':
                    mode = None
                hn = re.sub(r'^[\d.]+ ', '', h)
                sec, ntab = hn, 0
                in_appx_sec = hn in APPX
                cur = appx if (in_appx_sec or mode == 'appx') else body
                cmd = r'\section' if lvl == 2 else r'\subsection'
                if in_appx_sec:
                    cmd = r'\subsection' if lvl == 3 else r'\section'
                cur.append(f'{cmd}{{{inline(hn)}}}\n\\label{{sec:{re.sub(r"[^a-z0-9]+", "-", hn.lower())}}}\n')
            i += 1
            continue
        if mode == 'refs':
            if l.startswith('- '):
                body.append(r'\noindent\hangindent=1em ' + inline(l[2:]) + '\n\n')
            i += 1
            continue
        if l.startswith('|'):
            cap = ''
            if para and len(para) <= 3:
                cap = ' '.join(x.strip() for x in para)
                para.clear()
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(lines[i])
                i += 1
            dest = appx if (sec, ntab) in APPX_TAB else cur
            if dest is appx and cur is not appx:
                body.append(f'(Table in Appendix~\\ref{{tab:{re.sub(r"[^a-z0-9]+", "-", sec.lower())}-{ntab}}}.)\n')
                cap = (cap + ' ' if cap else '') + f'({sec})'
            t = float_table(rows, cap)
            k = t.rindex('\\end{table')
            t = t[:k] + f'\\label{{tab:{re.sub(r"[^a-z0-9]+", "-", sec.lower())}-{ntab}}}\n' + t[k:]
            dest.append(t)
            ntab += 1
            continue
        m = re.match(r'^!\[([^]]*)\]\(([^)]*)\)', l)
        if m:
            flush()
            dest = appx if (m.group(2) in APPX_FIG or cur is appx) else cur
            dest.append(f'\\begin{{figure}}[t]\n\\centering\n\\includegraphics[width=\\columnwidth]{{../{m.group(2)}}}\n'
                        f'\\caption{{{inline(m.group(1))}.}}\\label{{fig:{m.group(2)}}}\n\\end{{figure}}\n')
            i += 1
            continue
        if l.startswith('- '):
            flush()
            items = []
            while i < len(lines) and (lines[i].startswith('- ') or (lines[i].startswith('  ') and items)):
                if lines[i].startswith('- '):
                    items.append(lines[i][2:].strip())
                else:
                    items[-1] += ' ' + lines[i].strip()
                i += 1
            tgt = abstract if mode == 'abs' else cur
            tgt.append('\\begin{itemize}\\setlength\\itemsep{0pt}\n' + ''.join(r'\item ' + inline(x) + '\n' for x in items) + '\\end{itemize}\n')
            continue
        if not l.strip():
            flush()
        else:
            para.append(l)
        i += 1
    flush()
    if mode == 'refs':
        body.append('\\end{small}\n')
    auth = '\n\\And\n'.join(f'{n} \\\\ {a}' for n, a in AUTHORS)
    head = (r'''\documentclass[11pt]{article}
\usepackage{acl}
\usepackage{times}
\usepackage{latexsym}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{microtype}
\usepackage{inconsolata}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{url}
''' + f'\\title{{{inline(title)}}}\n\\author{{{auth} \\\\ \\\\ \\textbf{{{TEAM}}}}}\n'
            + '\\begin{document}\n\\maketitle\n\\begin{abstract}\n' + ''.join(abstract) + '\\end{abstract}\n')
    head = head.replace('\\begin{document}', '\\usepackage{lastpage}\n\\begin{document}')
    return head + '\n'.join(body) + ('\n\\appendix\n\\label{appx}\n' + '\n'.join(appx) if appx else '') + '\n\\end{document}\n'


if __name__ == '__main__':
    tex = convert(open(SRC, encoding='utf-8').read())
    open(OUT, 'w', encoding='utf-8', newline='\n').write(tex)
    print('wrote', OUT)
