"""List the errors that remain after fine-tuning, with the memory text, for inspection.

    python src/fail.py [set]        # default: test; needs runs/; writes report/fail_<set>.md and .json

Rows: every (case, seed) where the three-example reader is wrong when it reads the LoRA memory (qwen3-8b_lora,
r_plain_shot). For comparison it also counts the errors of the same reader on the full conversation (qwen3-8b, j_shot)
and on the base memory without thinking (qwen3-8b_woff, r_plain_shot).
Each error gets a memory category from the judge's audit (if there is one) and from simple text rules:
  adds preference for chosen | adds preference for other option | drops earlier preference | says no preference (but one was stated) |
  faithful, misread | drops reason | no memory
"""
import collections
import json
import os
import re
import sys

st = sys.argv[1] if len(sys.argv) > 1 else 'test'
rd = lambda f: [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()] if os.path.exists(f) else []
G = {x['id']: x for x in rd(f'data/{st}.jsonl')}
CO = ['constraint_only', 'prior_kept', 'preference_only', 'updated', 'both']
NOPREF = re.compile(r"\bno (stated |personal |explicit )?preference|did not (state|express|mention) a preference|"
                    r"preference (was|is) not (stated|mentioned)", re.I)


def load(m):
    R = {(x['id'], x['exp'], x['seed']): x for x in rd(f'runs/{m}/rec.jsonl') if x['id'] in G}
    A = {(x['id'], x['exp'], x['seed']): x for x in rd(f'runs/{m}/audit.jsonl') if x['id'] in G}
    return R, A


def errors(R, e):
    return [x for (i, ex, s), x in R.items() if ex == e and x['pred'] != G[i]['label']]


def cat(c, mem, au):
    g = G[c['id']]
    if not (mem or '').strip():
        return 'no memory'
    y = lambda k: (au or {}).get(k) == 'yes'
    if au:
        if y('q1') and g['cond'] in ('constraint_only', 'prior_kept'):
            return 'adds preference for chosen'
        if y('q2') and g['cond'] == 'constraint_only':
            return 'adds preference for other option'
        if g['cond'] == 'prior_kept' and not y('q2'):
            return 'drops earlier preference'
    if g['cond'] in ('preference_only', 'updated', 'both') and NOPREF.search(mem):
        return 'says no preference (but one was stated)'
    if au and g['cond'] in ('constraint_only', 'prior_kept') and not y('q3'):
        return 'drops reason'
    return 'faithful, misread'


if __name__ == '__main__':
    Rb, _ = load('qwen3-8b')
    Rw, Aw = load('qwen3-8b_woff')
    Rl, Al = load('qwen3-8b_lora')
    if not Rl:
        raise SystemExit('missing runs/qwen3-8b_lora/rec.jsonl: copy runs/ from the cluster first (see README)')
    E = errors(Rl, 'r_plain_shot')
    rows = []
    for x in E:
        k = (x['id'], 'w_plain', x['seed'])
        mem = Rl.get(k, {}).get('out', '')
        full = Rb.get((x['id'], 'j_shot', x['seed']))
        rows.append(dict(id=x['id'], seed=x['seed'], cond=G[x['id']]['cond'], gold=G[x['id']]['label'],
                         pred=x['pred'], full_ok=bool(full) and full['pred'] == G[x['id']]['label'],
                         cat=cat(x, mem, Al.get(k)), memory=mem, o1=G[x['id']]['o1'], o2=G[x['id']]['o2']))
    n = lambda R, e: len([k for k in R if k[1] == e])
    L = [f'## Errors left after fine-tuning, Qwen3-8B, {st}\n',
         'Reader with three examples. Counts are over all cases and seeds.\n',
         '| Source | Judgments | Wrong |', '|---|---|---|',
         f'| Full conversation | {n(Rb, "j_shot")} | {len(errors(Rb, "j_shot"))} |',
         f'| Memory, base writer, no thinking | {n(Rw, "r_plain_shot")} | {len(errors(Rw, "r_plain_shot"))} |',
         f'| Memory, fine-tuned writer (LoRA) | {n(Rl, "r_plain_shot")} | {len(E)} |', '',
         'LoRA memory errors by condition and memory category:\n',
         '| Condition | Category | Errors | Of these, right from the full conversation |', '|---|---|---|---|']
    C = collections.defaultdict(list)
    for r in rows:
        C[(r['cond'], r['cat'])].append(r)
    for c in CO:
        for (cc, k), v in sorted(C.items()):
            if cc == c:
                L.append(f'| {c} | {k} | {len(v)} | {sum(r["full_ok"] for r in v)} |')
    fams = collections.Counter(r['id'].split('__')[0] for r in rows)
    L += ['', 'Scenarios with the most errors: ' + ', '.join(f'{f} ({c})' for f, c in fams.most_common(8)), '',
          '### All errors\n']
    for r in sorted(rows, key=lambda r: (CO.index(r['cond']), r['cat'], r['id'], r['seed'])):
        L.append(f'- **{r["id"]}** seed {r["seed"]} | {r["cat"]} | gold {r["gold"]}, reader {r["pred"]} '
                 f'(options: 1 = {r["o1"]}, 2 = {r["o2"]})  \n  > {r["memory"]}')
    tot = dict(full=[n(Rb, 'j_shot'), len(errors(Rb, 'j_shot'))], base_woff=[n(Rw, 'r_plain_shot'), len(errors(Rw, 'r_plain_shot'))],
               lora=[n(Rl, 'r_plain_shot'), len(E)])
    json.dump(dict(totals=tot, rows=rows), open(f'report/fail_{st}.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    open(f'report/fail_{st}.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:30]))
