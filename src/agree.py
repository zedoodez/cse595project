import collections
import csv
import json
import os

K = json.load(open('annot/key.json'))
G = {x['id']: x for x in map(json.loads, open('data/test.jsonl'))}
M = {'1': 'OPTION_1', '2': 'OPTION_2', 'U': 'UNKNOWN'}
rd = lambda f: list(csv.DictReader(open(f, newline='', encoding='utf-8-sig'))) if os.path.exists(f) else []
ld = lambda n: {x['item']: M.get(x['label'].strip().upper()) for x in rd(f'annot/labels_{n}.csv')}
A, B, C = ld('A'), ld('B'), ld('C')
I = [i for i in K if A.get(i) and B.get(i)]
p = lambda v: 100 * sum(v) / len(v) if v else float('nan')
print('labeled by both', len(I), 'of', len(K))
if not I:
    raise SystemExit
po = sum(A[i] == B[i] for i in I) / len(I)
ca, cb = collections.Counter(A[i] for i in I), collections.Counter(B[i] for i in I)
pe = sum(ca[k] * cb[k] for k in M.values()) / len(I) ** 2
ka = (po - pe) / (1 - pe) if pe < 1 else 1.0
D = [i for i in I if A[i] != B[i]]
if D and not C:
    R = {x['item']: x for x in rd('annot/labels_A.csv')}
    with open('annot/labels_C.csv', 'w', newline='', encoding='utf-8-sig') as f:
        o = csv.DictWriter(f, ['item', 'conversation', 'option_1', 'option_2', 'label'])
        o.writeheader()
        o.writerows(dict(R[i], label='') for i in D)
    print('wrote annot/labels_C.csv for the third annotator:', len(D))
F = {i: A[i] if A[i] == B[i] else C.get(i) for i in I}
g = lambda i: G[K[i]]['label']
U = [i for i in I if F[i]]
J = dict(n=len(I), agree=po, kappa=ka, disagree=len(D), resolved=sum(bool(C.get(i)) for i in D),
         a_gold=p([A[i] == g(i) for i in I]) / 100, b_gold=p([B[i] == g(i) for i in I]) / 100,
         final_n=len(U), final_gold=p([F[i] == g(i) for i in U]) / 100,
         cond={c: p([F[i] == g(i) for i in U if G[K[i]]['cond'] == c]) / 100 for c in ('constraint_only', 'prior_kept', 'preference_only', 'updated', 'both')},
         differ=[dict(id=K[i], gold=g(i), human=F[i]) for i in U if F[i] != g(i)])
json.dump(J, open('report/agree.json', 'w'), indent=1)
L = ['## Human label check, test set\n', f'- Cases labeled by both annotators: {J["n"]} of {len(K)}',
     f'- Agreement between annotators: {100 * po:.1f}%, Cohen\'s kappa {ka:.2f}',
     f'- Disagreements: {len(D)}, resolved by the third annotator: {J["resolved"]}',
     f'- Annotator A vs generated label: {100 * J["a_gold"]:.1f}%; annotator B: {100 * J["b_gold"]:.1f}%',
     f'- Final human label vs generated label: {100 * J["final_gold"]:.1f}% of {len(U)}', '', '| Condition | Final human label = generated label (%) |', '|---|---|']
L += [f'| {c} | {100 * v:.1f} |' for c, v in J['cond'].items()]
L += ['', 'Cases where they differ:', ''] + [f'- {x["id"]}: generated {x["gold"]}, human {x["human"]}' for x in J['differ']]
open('report/agree.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
