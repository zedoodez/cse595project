import collections
import json
import os

rd = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
G = {x['id']: x for x in rd('data/test.jsonl')}
CO = ['constraint_only', 'prior_kept', 'preference_only', 'updated', 'both']
S = [('Full conversation', 'qwen3-8b', 'a_full'), ('Memory, plain writer', 'qwen3-8b', 'a_plain'),
     ('Memory, writer + reminder', 'qwen3-8b', 'a_remind'), ('Memory, structured writer', 'qwen3-8b', 'a_struct'),
     ('Memory, plain writer, no thinking', 'qwen3-8b_woff', 'a_plain'), ('Memory, fine-tuned writer (LoRA)', 'qwen3-8b_lora', 'a_plain')]
p = lambda v, f: f'{100 * sum(map(f, v)) / len(v):5.1f}' if v else '  -  '
L = ['## Recommendation answers, Qwen3-8B, test (150 cases, 1 seed)\n',
     'The new request removes the constraint. A judge model (Qwen3.8-27B) reads each answer.\n',
     '| Source | Condition | n | Recommends chosen | Recommends other | No recommendation | Says user prefers chosen | Says user prefers other |',
     '|---|---|---|---|---|---|---|---|']
J = {}
for n, m, e in S:
    d = [x for x in rd(f'runs/{m}/recj.jsonl') if x['exp'] == e and x['id'] in G]
    for c in CO:
        v = [x for x in d if G[x['id']]['cond'] == c]
        if v:
            r = [p(v, lambda x: x['rec'] == 'chosen'), p(v, lambda x: x['rec'] == 'other'), p(v, lambda x: x['rec'] == 'none'),
                 p(v, lambda x: x['pc'] == 'yes'), p(v, lambda x: x['po'] == 'yes')]
            L.append(f'| {n} | {c} | {len(v)} | ' + ' | '.join(r) + ' |')
            J[f'{n}|{c}'] = [float(z) for z in r]
open('report/rec.md', 'w').write('\n'.join(L) + '\n')
json.dump(J, open('report/rec.json', 'w'), indent=1)
print('\n'.join(L))
