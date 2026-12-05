import argparse
import collections
import json
import random

a = argparse.ArgumentParser()
a.add_argument('--model', default='qwen3-8b')
a.add_argument('--sets', nargs='+', default=['test'])
a.add_argument('--tag', default='')
a.add_argument('--boot', type=int, default=2000)
a = a.parse_args()
CO = ['constraint_only', 'prior_kept', 'preference_only', 'updated', 'both']
LB = ['OPTION_1', 'OPTION_2', 'UNKNOWN']


def rd(f):
    return [json.loads(l) for l in open(f) if l.strip()]


G = {x['id']: x for s in a.sets for x in rd(f'data/{s}.jsonl')}
R = collections.defaultdict(dict)
for x in rd(f'runs/{a.model}/rec.jsonl'):
    if x['id'] in G:
        R[(x['set'], x['exp'])][(x['id'], x['seed'])] = x
for (s, e) in [k for k in R if k[1].startswith('j_remind_o') and max(z[1] for z in R[k]) >= 5]:
    v = {}
    for (i, sd), x in R[(s, e)].items():
        v.setdefault((i, sd // 5), []).append(x)
    for (i, g), xs in v.items():
        if len(xs) == 5:
            xs.sort(key=lambda x: x['seed'])
            c = collections.Counter(x['pred'] for x in xs)
            m = max(c.values())
            p = next(x['pred'] for x in xs if c[x['pred']] == m)
            R[(s, 'j_vote5')][(i, g)] = dict(id=i, seed=g, pred=p, nin=sum(x['nin'] for x in xs), nout=sum(x['nout'] for x in xs))
    R[(s, e)] = {k: x for k, x in R[(s, e)].items() if k[1] < 3}
for s in a.sets:
    for n, f in (('b_choice', lambda g: g['chosen']), ('b_unknown', lambda g: 'UNKNOWN')):
        R[(s, n)] = {(i, 0): dict(id=i, seed=0, pred=f(g), nin=0, nout=0) for i, g in G.items() if g['set'] == s}
CH = {'j_two': ['s1'], **{f'r_{f}_{x}': [f'w_{f}'] for f in ('plain', 'remind', 'struct', 'plain40', 'plain160') for x in ('direct', 'remind', 'shot')}}


def met(v):
    o = {}
    ok = lambda x: x['pred'] == G[x['id']]['label']
    f = lambda xs: sum(map(ok, xs)) / len(xs) if xs else float('nan')
    o['acc'] = f(v)
    for c in CO:
        o[c] = f([x for x in v if G[x['id']]['cond'] == c])
    o['hard'] = f([x for x in v if G[x['id']]['cond'] in CO[:2]])
    u = [x for x in v if G[x['id']]['cond'] == 'constraint_only']
    o['unsup'] = sum(x['pred'] in LB[:2] for x in u) / max(len(u), 1)
    k = [x for x in v if G[x['id']]['cond'] != 'constraint_only']
    o['overunk'] = sum(x['pred'] == 'UNKNOWN' for x in k) / max(len(k), 1)
    o['choice'] = sum(x['pred'] == G[x['id']]['chosen'] for x in v) / len(v)
    o['invalid'] = sum(x['pred'] is None for x in v) / len(v)
    return o


def ci(v, rng):
    KS = dict(acc=CO, hard=CO[:2], constraint_only=CO[:1], prior_kept=CO[1:2])
    fm = collections.defaultdict(lambda: {k: [0, 0] for k in KS})
    for x in v:
        g = G[x['id']]
        for k, cs in KS.items():
            if g['cond'] in cs:
                fm[g['fam']][k][0] += x['pred'] == g['label']
                fm[g['fam']][k][1] += 1
    fs = list(fm.values())
    b = {k: [] for k in KS}
    for _ in range(a.boot):
        w = rng.choices(fs, k=len(fs))
        for k in KS:
            b[k].append(sum(z[k][0] for z in w) / max(sum(z[k][1] for z in w), 1))
    for k in KS:
        b[k].sort()
    return {k: (b[k][int(.025 * a.boot)], b[k][int(.975 * a.boot)]) for k in KS}


def pr(v):
    o = {}
    for l in LB:
        tp = sum(x['pred'] == l == G[x['id']]['label'] for x in v)
        p = sum(x['pred'] == l for x in v)
        g = sum(G[x['id']]['label'] == l for x in v)
        o[l] = (tp / p if p else float('nan'), tp / g if g else float('nan'))
    return o


T = {}
rng = random.Random(0)
for (s, e), d in sorted(R.items()):
    if e[0] not in 'jrb':
        continue
    v = list(d.values())
    o = met(v)
    sd = sorted({x['seed'] for x in v})
    ps = [met([x for x in v if x['seed'] == z])['acc'] for z in sd]
    o['seeds'] = ps
    o['n'] = len(v)
    for k, z in ci(v, rng).items():
        o['ci_' + k] = z
    o['pr'] = pr(v)
    ni = sum(x['nin'] for x in v) / len(v)
    no = sum(x['nout'] for x in v) / len(v)
    for c in CH.get(e, []):
        w = list(R[(s, c)].values())
        if w:
            ni += sum(x['nin'] for x in w) / len(w)
            no += sum(x['nout'] for x in w) / len(w)
    o['nin'], o['nout'] = ni, no
    T[(s, e)] = o

MM = {}
for (s, e), d in R.items():
    t1 = 'on' if (s, 'j_direct_on') in R else 'off'
    if e.startswith('r_'):
        z = e.rsplit('_', 1)[1]
        fu = R.get((s, 'j_shot' if z == 'shot' else f'j_{z}_{t1}'), {})
        for c in CO + ['all', 'hard']:
            ks = [k for k in d if k in fu and (c == 'all' or G[k[0]]['cond'] == c or (c == 'hard' and G[k[0]]['cond'] in CO[:2]))]
            fc = [k for k in ks if fu[k]['pred'] == G[k[0]]['label']]
            fw = [k for k in ks if fu[k]['pred'] != G[k[0]]['label']]
            MM[(s, e, c)] = dict(n=len(ks), full_ok=len(fc), lost=sum(d[k]['pred'] != G[k[0]]['label'] for k in fc),
                                 full_bad=len(fw), fixed=sum(d[k]['pred'] == G[k[0]]['label'] for k in fw))
WD = {}
for (s, e), d in R.items():
    if e.startswith('w_'):
        b = int(e[7:]) if e[7:].isdigit() else 80
        n = [len(x['out'].split()) for x in d.values()]
        WD[(s, e)] = dict(mean=sum(n) / len(n), over=sum(z > b for z in n) / len(n), empty=sum(z == 0 for z in n) / len(n))

json.dump(dict(T={'|'.join(k): v for k, v in T.items()}, MM={'|'.join(k): v for k, v in MM.items()},
               WD={'|'.join(k): v for k, v in WD.items()}), open(f'report/{a.model}{a.tag}.json', 'w'), indent=1)

NM = [('b_choice', 'Always chosen option'), ('b_unknown', 'Always UNKNOWN'),
      ('j_direct_off', 'Full, no thinking'), ('j_neutral_off', 'Full, no thinking + neutral'), ('j_remind_off', 'Full, no thinking + reminder'),
      ('j_direct_on', 'Full, thinking'), ('j_neutral_on', 'Full, thinking + neutral'), ('j_remind_on', 'Full, thinking + reminder'),
      ('j_shot', 'Full, thinking + examples'), ('j_two', 'Full, thinking + two-step'), ('j_vote5', 'Full, thinking + reminder, vote of 5'),
      ('r_plain_direct', 'Memory plain'), ('r_remind_direct', 'Memory reminder'), ('r_struct_direct', 'Memory structured'),
      ('r_plain40_direct', 'Memory plain, 40 words'), ('r_plain160_direct', 'Memory plain, 160 words'),
      ('r_plain_remind', 'Memory plain, reader reminder'), ('r_remind_remind', 'Memory reminder, reader reminder'),
      ('r_struct_remind', 'Memory structured, reader reminder'),
      ('r_plain_shot', 'Memory plain, reader examples'), ('r_remind_shot', 'Memory reminder, reader examples'),
      ('r_struct_shot', 'Memory structured, reader examples')]
p = lambda z: '  -  ' if z != z else f'{100 * z:5.1f}'
L = []
for s in a.sets:
    n = sum(g['set'] == s for g in G.values())
    L += [f'\n## {s} ({n} cases)\n', '| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for e, nm in NM:
        if (s, e) in T:
            o = T[(s, e)]
            if (s, 'j_direct_on') not in T:
                nm = nm.replace('Full, thinking + ', 'Full + ')
            L.append(f'| {nm} | {p(o["acc"])} | {p(o["ci_acc"][0])}–{p(o["ci_acc"][1])} | ' + ' | '.join(p(o[c]) for c in CO)
                     + f' | {p(o["unsup"])} | {p(o["overunk"])} | {p(o["invalid"])} | {o["nout"]:.0f} |')
    L += ['\nMemory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.\n',
          '| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |', '|---|---|---|---|---|']
    for e, nm in NM:
        if (s, e, 'hard') in MM:
            m = MM[(s, e, 'hard')]
            L.append(f'| {nm} | {m["full_ok"]} | {m["lost"]} ({p(m["lost"] / max(m["full_ok"], 1))}%) | {m["full_bad"]} | {m["fixed"]} ({p(m["fixed"] / max(m["full_bad"], 1))}%) |')
    L += ['\n| Writer | Mean words | Over budget % |', '|---|---|---|']
    for (s2, e), w in sorted(WD.items()):
        if s2 == s:
            L.append(f'| {e} | {w["mean"]:.0f} | {p(w["over"])} |')
open(f'report/{a.model}{a.tag}.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
