"""95% Wilson intervals and paired exact McNemar tests for the recommendation answers (n = 30 per cell, Section 5.5).

Wilson instead of the family bootstrap used elsewhere: each cell has one case per family, and the bootstrap interval of 0/30
collapses to a point. McNemar because all sources answer the same 30 cases.
"""
import json
import math
import os

rd = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
G = {x['id']: x for x in rd('data/test.jsonl')}
S = {'Full conversation': ('qwen3-8b', 'a_full'), 'Memory, plain writer': ('qwen3-8b', 'a_plain'),
     'Memory, writer + reminder': ('qwen3-8b', 'a_remind'), 'Memory, structured writer': ('qwen3-8b', 'a_struct'),
     'Memory, plain writer, no thinking': ('qwen3-8b_woff', 'a_plain'), 'Memory, fine-tuned writer (LoRA)': ('qwen3-8b_lora', 'a_plain')}
M = {'Recommends chosen': lambda x: x['rec'] == 'chosen', 'Says user prefers chosen': lambda x: x['pc'] == 'yes',
     'Says user prefers other': lambda x: x['po'] == 'yes'}
PAIRS = [('Full conversation', 'Memory, plain writer'), ('Full conversation', 'Memory, writer + reminder'),
         ('Full conversation', 'Memory, structured writer'), ('Memory, plain writer, no thinking', 'Memory, fine-tuned writer (LoRA)')]


def wilson(k, n, z=1.959964):
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * max(0., c - h), 100 * min(1., c + h)


def mcnemar(b, c):
    n = b + c
    return min(1., 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n) if n else 1.


A = {s: {x['id']: x for x in rd(f'runs/{m}/recj.jsonl') if x['exp'] == e and x['id'] in G} for s, (m, e) in S.items()}
L = ['## Recommendation answers: 95% Wilson intervals and paired exact McNemar tests (Qwen3-8B, test, 1 seed)\n',
     '| Condition | Measure | Source | k / n | % (95% CI) |', '|---|---|---|---|---|']
J = {}
for c in ('constraint_only', 'prior_kept'):
    ids = sorted(i for i in G if G[i]['cond'] == c)
    for mn, f in M.items():
        for s in S:
            k = sum(f(A[s][i]) for i in ids if i in A[s])
            n = sum(i in A[s] for i in ids)
            lo, hi = wilson(k, n)
            L.append(f'| {c} | {mn} | {s} | {k} / {n} | {100 * k / n:.1f} ({lo:.1f}–{hi:.1f}) |')
            J[f'{c}|{mn}|{s}'] = [k, n, round(lo, 1), round(hi, 1)]
L += ['', '| Condition | Measure | Source A | Source B | only A | only B | exact p |', '|---|---|---|---|---|---|---|']
for c in ('constraint_only', 'prior_kept'):
    ids = sorted(i for i in G if G[i]['cond'] == c)
    for mn, f in M.items():
        for a, b in PAIRS:
            ii = [i for i in ids if i in A[a] and i in A[b]]
            x, y = sum(f(A[a][i]) and not f(A[b][i]) for i in ii), sum(f(A[b][i]) and not f(A[a][i]) for i in ii)
            L.append(f'| {c} | {mn} | {a} | {b} | {x} | {y} | {mcnemar(x, y):.3f} |')
            J[f'{c}|{mn}|{a}|{b}'] = [x, y, round(mcnemar(x, y), 4)]
open('report/rec_ci.md', 'w').write('\n'.join(L) + '\n')
json.dump(J, open('report/rec_ci.json', 'w'), indent=1)
print('\n'.join(L))
