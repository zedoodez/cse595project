import json
import re
import sys
import numpy as np


def rd(s):
    return [json.loads(l) for l in open(f'data/{s}.jsonl')]


def tok(c):
    return re.findall(r"[a-z']+", ' '.join(m['content'] for m in c['conv'] if m['role'] == 'user').lower())


def rel(c):
    return 'unknown' if c['label'] == 'UNKNOWN' else 'chosen' if c['label'] == c['chosen'] else 'other'


def fit(X, y, k, it=300, lr=.5, l2=1e-2):
    W = np.zeros((X.shape[1], k))
    Y = np.eye(k)[y]
    for _ in range(it):
        z = X @ W
        p = np.exp(z - z.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        W -= lr * (X.T @ (p - Y) / len(y) + l2 * W)
    return W


def run(tr, te, f):
    v = sorted({w for c in tr for w in tok(c)})
    ix = {w: i for i, w in enumerate(v)}
    cl = sorted({f(c) for c in tr})

    def mat(d):
        X = np.zeros((len(d), len(v) + 1))
        for i, c in enumerate(d):
            for w in tok(c):
                if w in ix:
                    X[i, ix[w]] = 1
        X[:, -1] = 1
        return X
    W = fit(mat(tr), np.array([cl.index(f(c)) for c in tr]), len(cl))
    pr = (mat(te) @ W).argmax(1)
    top = sorted(zip(W[:-1].max(1) - W[:-1].min(1), v))[-8:]
    return sum(cl[p] == f(c) for p, c in zip(pr, te)), [w for _, w in top]


for s in sys.argv[1:]:
    d = rd(s)
    fs = sorted({c['fam'] for c in d})
    for nm, f in (('label relation', rel), ('condition', lambda c: c['cond'])):
        ok = 0
        for j in range(5):
            h = set(fs[j::5])
            n, top = run([c for c in d if c['fam'] not in h], [c for c in d if c['fam'] in h], f)
            ok += n
        print(f'{s:9} {nm:15} acc={ok / len(d):.3f}  top words: {top}')
d, t = rd('dev'), rd('test')
for a, b, n in ((d, t, 'dev->test'), (t, rd('peer'), 'test->peer'), (rd('peer'), t, 'peer->test')):
    k, _ = run(a, b, rel)
    print(n, f'label relation acc={k / len(b):.3f}')
