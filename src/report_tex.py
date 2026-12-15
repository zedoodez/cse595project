"""Convert report/report.md into an ACL-format LaTeX paper (report/acl/report.tex).

Build the PDF from report/acl/:  tectonic report.tex   (or pdflatex report.tex)
Sections or tables listed in APPX are moved to the appendix to keep the main text within the page limit.
"""
import re
import textwrap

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


def table(rows):
    cells = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows if not re.match(r'^\|[-|\s]+\|$', r.strip())]
    n = max(len(r) for r in cells)
    spec = 'l' + 'r' * (n - 1) if all(re.match(r'^[\d.–\- /()%]*$', r[-1] or '0') for r in cells[1:]) else 'l' * n
    if cells[0][0] == 'Point raised':
        spec = r'@{}>{\raggedright\arraybackslash}p{0.31\linewidth}>{\raggedright\arraybackslash}p{\dimexpr0.69\linewidth-2\tabcolsep\relax}@{}'
    def header(c):
        width = 12 if n >= 8 else 19
        lines = textwrap.wrap(c, width, break_long_words=False, break_on_hyphens=False)
        return r'\shortstack[l]{' + r'\\'.join(r'\textbf{' + inline(x) + '}' for x in lines) + '}'
    L = [r'\begin{tabular}{' + spec + '}', r'\toprule']
    for i, r in enumerate(cells):
        r = r + [''] * (n - len(r))
        f = header if i == 0 else inline
        L.append(' & '.join(f(c) for c in r) + r' \\')
        if i == 0:
            L.append(r'\midrule')
    L.append(r'\bottomrule')
    L.append(r'\end{tabular}')
    return n, '\n'.join(L)


def float_table(rows, cap):
    n, tab = table(rows)
    longest = max(len(r) for r in rows)
    wide = n >= 5 or longest > 75
    env = 'table*' if wide else 'table'
    cap = r'\caption{' + inline(cap) + '}\n' if cap else ''
    return (f'\\begin{{{env}}}[t]\n\\centering\\small\\setlength{{\\tabcolsep}}{{3pt}}\\renewcommand{{\\arraystretch}}{{1.12}}\n{cap}\\fitdata{{%\n{tab}}}\n\\end{{{env}}}\n')


def convert(md):
    lines = md.split('\n')
    title = lines[0].lstrip('# ').strip()
    body, appx, reviews, charts = [], [], [], []
    cur = body
    sec, ntab = '', 0
    i = 0
    para = []
    in_appx_sec = False
    abstract = []
    mode = None
    ref_no = 0
    refs = md.partition('## References')[2].partition('## Appendix')[0]
    ref_break = 1 + len(re.findall(r'^- ', refs, re.M)) // 2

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
                body.append('\\clearpage\\section*{References}\\label{refs}\n\\begin{small}\n')
            elif h.startswith('Appendix'):
                if mode == 'refs':
                    body.append('\\end{small}\n')
                mode = 'appx'
                cur = reviews
                reviews.append(r'\section{' + inline(re.sub(r'^Appendix [A-Z]: ', '', h)) + '}\n')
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
                ref_no += 1
                if ref_no == ref_break:
                    body.append(r'\newpage')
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
            key = re.sub(r"[^a-z0-9]+", "-", sec.lower()) + f'-{ntab}'
            if mode == 'appx':
                reviews.append(r'\normalsize\raggedright\renewcommand{\arraystretch}{1.45}' + '\n' + table(rows)[1])
            elif (sec, ntab) in APPX_TAB:
                captions = {
                    'RQ1': ['Full conversation, Qwen3.5-9B', 'Full conversation, Llama-3.1-8B', 'Per-class precision and recall, Qwen3-8B'],
                    'RQ2': ['Memory and full conversation, Qwen3.5-9B', 'Memory and full conversation, Llama-3.1-8B', 'Memory word budget, Qwen3-8B'],
                    'RQ3': ['Writer fine-tuning on the peer dataset', 'Writer fine-tuning on the test set with distractors']}
                if sec[:3] in captions:
                    cap = captions[sec[:3]][ntab - 1]
                elif sec == 'Recommendation answers':
                    cap = 'Recommendations and preference claims by source and condition'
                else:
                    cap = 'Reader accuracy by memory content'
                body[-1] = body[-1].rstrip(' .:\n') + r' (Appendix~B, Table~\ref{tab:' + key + '}).\n'
                appx.append(r'\begin{minipage}{\linewidth}\centering\small\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.02}\setlength{\abovecaptionskip}{4pt}' +
                            r'\tabletype\caption{' + inline(cap) + r'.}\label{tab:' + key + r'}\fitdata{%' + '\n' +
                            table(rows)[1] + '}\n' + r'\end{minipage}\par\smallskip')
            else:
                cur.append(float_table(rows, cap))
            ntab += 1
            continue
        m = re.match(r'^!\[([^]]*)\]\(([^)]*)\)', l)
        if m:
            flush()
            if m.group(2) in APPX_FIG:
                charts.append(r'\begin{minipage}{0.48\linewidth}\centering\figuretype\includegraphics[width=\linewidth]{../' +
                              m.group(2) + r'}\caption{' + inline(m.group(1)) + r'.}\end{minipage}')
                i += 1
                continue
            dest = cur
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
            tgt.append('\\begin{itemize}\\setlength\\itemsep{0pt}\\setlength\\parsep{1pt}\n' + ''.join(r'\item ' + inline(x) + '\n' for x in items) + '\\end{itemize}\n')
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
\usepackage{array}
\newsavebox{\databox}
\newcommand{\fitdata}[1]{\sbox{\databox}{#1}\ifdim\wd\databox>\linewidth\resizebox{\linewidth}{!}{\usebox{\databox}}\else\usebox{\databox}\fi}
\makeatletter
\newcommand{\tabletype}{\def\@captype{table}}
\newcommand{\figuretype}{\def\@captype{figure}}
\makeatother
\usepackage{url}
''' + f'\\title{{{inline(title)}}}\n\\author{{{auth} \\\\ \\\\ \\textbf{{{TEAM}}}}}\n'
            + '\\begin{document}\n\\maketitle\n\\begin{abstract}\n' + ''.join(abstract) + '\\end{abstract}\n')
    head = head.replace('\\begin{document}', '\\usepackage{lastpage}\n\\begin{document}')
    extra = [r'\onecolumn\appendix\raggedbottom\setlength{\parindent}{0pt}', r'\begingroup', *reviews, r'\endgroup',
             r'\clearpage\section{Supplementary results}', *appx]
    if charts:
        extra.append(r'\par\noindent' + r'\hfill'.join(charts[:2]) + r'\par\medskip')
        extra.extend(r'\centerline{' + c + '}' for c in charts[2:])
    return head + '\n'.join(body + extra) + '\n\\end{document}\n'


if __name__ == '__main__':
    tex = convert(open(SRC, encoding='utf-8').read())
    open(OUT, 'w', encoding='utf-8', newline='\n').write(tex)
    print('wrote', OUT)
