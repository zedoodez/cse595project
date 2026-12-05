import csv
import json
import random

d = [json.loads(l) for l in open('data/test.jsonl')]
r = random.Random(595)
r.shuffle(d)
K = {f'{i + 1:03d}': x['id'] for i, x in enumerate(d)}
json.dump(K, open('annot/key.json', 'w'), indent=1)
H = ['item', 'conversation', 'option_1', 'option_2', 'label']


def row(i, x):
    t = '\n'.join(('User: ' if m['role'] == 'user' else 'Assistant: ') + m['content'] for m in x['conv'])
    return [i, t, x['o1'], x['o2'], '']


for n in 'AB':
    v = [(f'{i + 1:03d}', x) for i, x in enumerate(d)]
    random.Random(n).shuffle(v)
    with open(f'annot/labels_{n}.csv', 'w', newline='', encoding='utf-8-sig') as f:
        o = csv.writer(f)
        o.writerow(H)
        o.writerows(row(i, x) for i, x in v)
print(len(d))
