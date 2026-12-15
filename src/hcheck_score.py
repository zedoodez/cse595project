"""Compare the judge model with the checked labels.

    python src/hcheck_score.py      # reads annot/hcheck/{audit,rec}.csv and key.json; writes report/hcheck.{md,json}

Questions are mapped back from the per-row option order (A/B) to chosen/other before comparing.
Reported per question: how often the judge equals the final label, Cohen's kappa, and for the yes/no questions
the judge's precision and recall for "yes". It also recomputes the headline rates with the final labels, and
counts how many first-pass labels the reviewer changed.
"""
import collections
import csv
import json
import os

D = 'annot/hcheck'
K = json.load(open(f'{D}/key.json', encoding='utf-8'))
rd = lambda f: list(csv.DictReader(open(f, newline='', encoding='utf-8-sig'))) if os.path.exists(f) else []
N = lambda v: (v or '').strip().lower()


def kappa(a, b):
    n = len(a)
    if not n:
        return float('nan')
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / n ** 2
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def human(kind, r, k):
    """Final labels in the judge's coordinates: audit -> q1 chosen, q2 other, q3 reason; rec -> rec, pc, po."""
    f = {c: N(r[f'final_{c}']) for c in ('q1', 'q2', 'q3')}
    sw = k['swap']
    if kind == 'audit':
        return dict(q1=f['q2' if sw else 'q1'], q2=f['q1' if sw else 'q2'], q3=f['q3'])
    rec = {'a': 'other' if sw else 'chosen', 'b': 'chosen' if sw else 'other', 'none': 'none'}.get(f['q1'])
    return dict(rec=rec, pc=f['q3' if sw else 'q2'], po=f['q2' if sw else 'q3'])


QN = {'audit': [('q1', 'says user prefers the chosen option'), ('q2', 'says user prefers the other option'),
                ('q3', 'gives an outside reason')],
      'rec': [('rec', 'which option is recommended'), ('pc', 'says user prefers the chosen option'),
              ('po', 'says user prefers the other option')]}

J, L = {}, ['## Checking the judge model (test set, seed 0)\n',
            'First-pass labels by an AI assistant (Claude), reviewed and corrected row by row by a team member. '
            'The final labels are compared with the judge model (Qwen3.8-27B).\n']
for kind in ('audit', 'rec'):
    rows = [r for r in rd(f'{D}/{kind}.csv') if all(N(r[f'final_{c}']) for c in ('q1', 'q2', 'q3'))]
    total = len(rd(f'{D}/{kind}.csv'))
    if not rows:
        L.append(f'{kind}: no finished rows yet.\n')
        continue
    ch = sum(N(r[f'first_{c}']) != N(r[f'final_{c}']) for r in rows for c in ('q1', 'q2', 'q3'))
    H = {r['item']: human(kind, r, K[kind][r['item']]) for r in rows}
    I = list(H)
    jd = {i: K[kind][i]['judge'] for i in I}
    j = dict(n=len(I), of=total, changed=ch, labels=3 * len(I), q={})
    L += [f'### {"Memory audit" if kind == "audit" else "Recommendation scoring"} ({len(I)} of {total} items)\n',
          f'The reviewer changed {ch} of {3 * len(I)} first-pass labels.\n',
          '| Question | Judge = final label (%) | Cohen\'s kappa | Judge "yes": precision | Judge "yes": recall |',
          '|---|---|---|---|---|']
    for q, name in QN[kind]:
        a, b = [N(jd[i].get(q)) for i in I], [H[i][q] for i in I]
        acc = sum(x == y for x, y in zip(a, b)) / len(I)
        tp, ny, hy = sum(x == 'yes' and y == 'yes' for x, y in zip(a, b)), a.count('yes'), b.count('yes')
        pr = tp / ny if ny else None
        rc = tp / hy if hy else None
        f = lambda v, d: '-' if v is None or q == 'rec' else f'{100 * v:.0f} ({tp}/{d})'
        L.append(f'| {name} | {100 * acc:.1f} | {kappa(a, b):.2f} | {f(pr, ny)} | {f(rc, hy)} |')
        j['q'][q] = dict(acc=acc, kappa=kappa(a, b), precision=pr, recall=rc)
    # headline rates per source and condition, judge vs final label
    key = 'q1' if kind == 'audit' else 'pc'
    L += ['', f'Rate of "{dict(QN[kind])[key]}" by source and condition, judge vs final label (small cells, 10 items each).'
          + (' The audit sample takes judge "yes" answers first in constraint_only cells, so these are not population rates;'
             ' compare the two columns, not the levels.' if kind == 'audit' else '') + '\n',
          '| Source | Condition | n | Judge (%) | Final label (%) |', '|---|---|---|---|---|']
    G = collections.defaultdict(list)
    for i in I:
        G[(K[kind][i]['src'], K[kind][i]['cond'])].append(i)
    j['cells'] = {}
    for (s, c), v in sorted(G.items()):
        a = sum(N(jd[i].get(key)) == 'yes' for i in v)
        b = sum(H[i][key] == 'yes' for i in v)
        L.append(f'| {s} | {c} | {len(v)} | {100 * a / len(v):.0f} | {100 * b / len(v):.0f} |')
        j['cells'][f'{s}|{c}'] = dict(n=len(v), judge=a / len(v), final=b / len(v))
    j['disagree'] = [dict(item=i, id=K[kind][i]['id'], src=K[kind][i]['src'], judge=jd[i], final=H[i])
                     for i in I if any(N(jd[i].get(q)) != H[i][q] for q, _ in QN[kind])]
    L += ['', f'Items where the judge differs from the final label: {len(j["disagree"])}', '']
    L += [f'- {x["item"]} ({x["id"]}, {x["src"]}): judge {x["judge"]}, final {x["final"]}' for x in j['disagree']]
    L.append('')
    J[kind] = j
os.makedirs('report', exist_ok=True)
json.dump(J, open('report/hcheck.json', 'w', encoding='utf-8'), indent=1)
open('report/hcheck.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
