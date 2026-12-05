import collections
import json
import sys

m = sys.argv[1] if len(sys.argv) > 1 else 'qwen3-8b'
st = sys.argv[2] if len(sys.argv) > 2 else 'test'
rd = lambda f: [json.loads(l) for l in open(f) if l.strip()]
G = {x['id']: x for x in rd(f'data/{st}.jsonl')}
R = {(x['id'], x['exp'], x['seed']): x for x in rd(f'runs/{m}/rec.jsonl') if x['id'] in G and x['exp'][0] in 'rw'}
A = {(x['id'], x['exp'], x['seed']): x for x in rd(f'runs/{m}/audit.jsonl') if x['id'] in G}
W = {k: x for k, x in R.items() if k[1][0] == 'w'}
NE = collections.Counter((k[1], G[k[0]]['cond']) for k in A if not (W[k].get('out') or '').strip())
A = [x for k, x in A.items() if (W[k].get('out') or '').strip()]
CO = ['constraint_only', 'prior_kept', 'preference_only', 'updated', 'both']
FM = ['w_plain', 'w_remind', 'w_struct', 'w_plain40', 'w_plain160']
p = lambda a, b: f'{100 * a / b:5.1f}' if b else '  -  '


def cat(x):
    c = G[x['id']]['cond']
    y = lambda k: x.get(k) == 'yes'
    if c == 'constraint_only':
        return 'adds preference for chosen' if y('q1') else 'faithful' if y('q3') else 'drops reason'
    if c == 'prior_kept':
        return ('adds preference for chosen' if y('q1') else 'drops earlier preference' if not y('q2')
                else 'faithful' if y('q3') else 'drops reason')


L = [f'## Memory audit, {m}, {st}\n', 'Share of memories for which the judge answered yes (%).\n',
     '| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |', '|---|---|---|---|---|---|---|---|']
for f in FM:
    for c in CO:
        v = [x for x in A if x['exp'] == f and G[x['id']]['cond'] == c]
        if v:
            L.append(f'| {f} | {c} | {len(v)} | ' + ' | '.join(p(sum(x.get(k) == 'yes' for x in v), len(v)) for k in ('q1', 'q2', 'q3'))
                     + f' | {p(sum(len([k for k in ("q1", "q2", "q3") if k in x]) < 3 for x in v), len(v))} | {NE[(f, c)]} |')
L += ['\nHard conditions: what the memory contains, and accuracy of the example-based reader on that memory.\n',
      '| Writer | Condition | Memory content | Share % | Reader accuracy % |', '|---|---|---|---|---|']
J = {}
for f in FM:
    for c in CO:
        v = [x for x in A if x['exp'] == f and G[x['id']]['cond'] == c]
        if v:
            J[f'{f}|{c}'] = [sum(x.get(k) == 'yes' for x in v) / len(v) for k in ('q1', 'q2', 'q3')]
for f in FM[:3]:
    for c in CO[:2]:
        v = [x for x in A if x['exp'] == f and G[x['id']]['cond'] == c]
        d = collections.defaultdict(list)
        for x in v:
            r = R.get((x['id'], 'r_' + f[2:] + '_shot', x['seed']))
            d[cat(x)].append(r['pred'] == G[x['id']]['label'] if r else None)
        for k in ('faithful', 'adds preference for chosen', 'drops earlier preference', 'drops reason'):
            if k in d:
                z = [q for q in d[k] if q is not None]
                L.append(f'| {f} | {c} | {k} | {p(len(d[k]), len(v))} | {p(sum(z), len(z))} |')
                J[f'{f}|{c}|{k}'] = dict(n=len(d[k]), share=len(d[k]) / len(v), acc=sum(z) / len(z) if z else None)
open(f'report/{m}_audit_{st}.md', 'w').write('\n'.join(L) + '\n')
J['empty'] = {f'{f}|{c}': n for (f, c), n in NE.items()}
json.dump(J, open(f'report/{m}_audit_{st}.json', 'w'), indent=1)
print('\n'.join(L))
