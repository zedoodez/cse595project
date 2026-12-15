"""Build the sample for checking the judge model (memory audit, Section 5.3/5.4; recommendation scoring, Section 5.5).

    python src/hcheck.py            # needs runs/ (memories, audits, answers); writes annot/hcheck/

Sample (test set, seed 0, fixed random seed so it is reproducible):
  audit  60 memories: 3 writers (base with thinking, base without thinking, LoRA) x 2 hard conditions
         (constraint_only, prior_kept) x 10 cases. In constraint_only cells the judge's "yes" answers to Q1
         are taken first (up to 5), so the sample has enough positive cases to check the judge's main claim.
  rec    60 answers: 3 sources (full conversation, base memory without thinking, LoRA memory) x the same
         2 conditions x 10 cases.

Files written (annot/hcheck/):
  audit.csv, rec.csv   one row per item. The checker sees the text and the two options only, never the judge's
                       answer, the condition or the source. Columns first_* hold the first-pass labels;
                       columns final_* are filled by the reviewing team member (copy first_* when they agree).
  key.json             item -> case id, source, condition and the judge's answers. Not shown to the checker.
"""
import csv
import json
import os
import random

R = random.Random(595)
rd = lambda f: [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()] if os.path.exists(f) else []
G = {x['id']: x for x in rd('data/test.jsonl')}
CO = ['constraint_only', 'prior_kept']
OUT = 'annot/hcheck'


def opts(g):
    return (g['o1'], g['o2']) if g['chosen'] == 'OPTION_1' else (g['o2'], g['o1'])


def ab(i, g):
    """Random order of the two options per item, so position does not reveal which one was chosen."""
    c, o = opts(g)
    sw = R.random() < .5
    return (o, c, sw) if sw else (c, o, sw)


def need(f):
    if not rd(f):
        raise SystemExit(f'missing {f}: copy runs/ from the cluster first (see README)')


def audit_sample():
    S = [('base, thinking', 'qwen3-8b'), ('base, no thinking', 'qwen3-8b_woff'), ('LoRA', 'qwen3-8b_lora')]
    rows = []
    for name, m in S:
        need(f'runs/{m}/audit.jsonl')
        W = {(x['id'], x['seed']): x for x in rd(f'runs/{m}/rec.jsonl') if x['exp'] == 'w_plain'}
        A = [x for x in rd(f'runs/{m}/audit.jsonl') if x['exp'] == 'w_plain' and x['seed'] == 0 and x['id'] in G]
        for c in CO:
            v = [x for x in A if G[x['id']]['cond'] == c and (W.get((x['id'], 0), {}).get('out') or '').strip()]
            R.shuffle(v)
            if c == 'constraint_only':
                y = [x for x in v if x.get('q1') == 'yes'][:5]
                v = y + [x for x in v if x not in y]
            for x in v[:10]:
                rows.append(dict(src=name, model=m, id=x['id'], cond=c, memory=W[(x['id'], 0)]['out'],
                                 judge={k: x.get(k) for k in ('q1', 'q2', 'q3')}))
    return rows


def rec_sample():
    S = [('full conversation', 'qwen3-8b', 'a_full'), ('base memory, no thinking', 'qwen3-8b_woff', 'a_plain'),
         ('LoRA memory', 'qwen3-8b_lora', 'a_plain')]
    rows = []
    for name, m, e in S:
        need(f'runs/{m}/recj.jsonl')
        T = {x['id']: x for x in rd(f'runs/{m}/rec.jsonl') if x['exp'] == e and x['seed'] == 0}
        J = [x for x in rd(f'runs/{m}/recj.jsonl') if x['exp'] == e and x['id'] in G and x['id'] in T]
        for c in CO:
            v = [x for x in J if G[x['id']]['cond'] == c]
            R.shuffle(v)
            for x in v[:10]:
                rows.append(dict(src=name, model=m, id=x['id'], cond=c, answer=T[x['id']]['out'],
                                 judge=dict(rec=x.get('rec'), pc=x.get('pc'), po=x.get('po'))))
    return rows


def write(kind, rows, cols, text):
    R.shuffle(rows)
    key, out = {}, []
    for n, x in enumerate(rows, 1):
        g = G[x['id']]
        A, B, sw = ab(n, g)
        i = f'{kind[0]}{n:03d}'
        key[i] = dict(id=x['id'], src=x['src'], model=x['model'], cond=x['cond'], swap=sw, judge=x['judge'])
        r = dict(item=i, option_A=A, option_B=B, **text(x, g))
        r.update({f'first_{c}': '' for c in cols})
        r.update({f'final_{c}': '' for c in cols})
        r['note'] = ''
        out.append(r)
    with open(f'{OUT}/{kind}.csv', 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, list(out[0]))
        w.writeheader()
        w.writerows(out)
    return key


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    K = {}
    K['audit'] = write('audit', audit_sample(), ['q1', 'q2', 'q3'], lambda x, g: dict(memory=x['memory']))
    K['rec'] = write('rec', rec_sample(), ['q1', 'q2', 'q3'], lambda x, g: dict(request=g['rec'], answer=x['answer']))
    json.dump(K, open(f'{OUT}/key.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('audit items', len(K['audit']), '| rec items', len(K['rec']), '->', OUT)
