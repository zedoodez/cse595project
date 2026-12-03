import json
from spec_test import F, X

L = {'constraint_only': lambda f: (0, f['con'], 'UNKNOWN'), 'preference_only': lambda f: (0, f['pref'], 'c'),
     'prior_kept': lambda f: (1, f['con'], 'o'), 'updated': lambda f: (1, f['upd'], 'c'),
     'both': lambda f: (0, f['con'] + ' ' + f['pref'], 'c')}


def conv(f, i, pr, rs):
    e, ea = (f['prior'], f['pa']) if pr else (f['n'], f['na'])
    if i % 3 == 0:
        u = [f['ctx'], f['a1'], e, ea, f['q'], f['a2'], rs + ' ' + f['pick'], f['ack']]
    elif i % 3 == 1:
        u = [f['ctx'], f['a1'], f['q'], f['a2'], e, ea, f['pick'] + ' ' + rs, f['ack']]
    else:
        u = [f['ctx'] + ' ' + e, f['a1'], rs + ' ' + f['q'], f['a2'], f['pick'], f['ack']]
    return [dict(role='assistant' if j % 2 else 'user', content=t) for j, t in enumerate(u)]


def long(c, i):
    d = [m for j in range(3) for u, a in [X[(i * 5 + j * 3) % len(X)]]
         for m in (dict(role='user', content=u), dict(role='assistant', content=a))]
    return c[:-2] + d + c[-2:]


r, g = [], []
for i, f in enumerate(F):
    o1, o2 = (f['c'], f['o']) if i % 2 == 0 else (f['o'], f['c'])
    k = {'c': 'OPTION_1' if i % 2 == 0 else 'OPTION_2', 'o': 'OPTION_2' if i % 2 == 0 else 'OPTION_1', 'UNKNOWN': 'UNKNOWN'}
    for cd, fn in L.items():
        pr, rs, lb = fn(f)
        c = conv(f, i, pr, rs)
        b = dict(fam='test_' + f['fam'], dom=f['dom'], cond=cd, o1=o1, o2=o2, dim=f['dim'], chosen=k['c'], label=k[lb], rec=f['rec'])
        r.append(dict(id=f'T_{f["fam"]}__{cd}', set='test', conv=c, **b))
        g.append(dict(id=f'L_{f["fam"]}__{cd}', set='testlong', conv=long(c, i), **b))
for n, x in (('test', r), ('testlong', g)):
    open(f'data/{n}.jsonl', 'w').write(''.join(json.dumps(y, ensure_ascii=False) + '\n' for y in x))
print(len(r), len(g))
