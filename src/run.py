import argparse
import json
import os
import re
import zlib
from prompts import judge, write, step1, ans

W = os.environ.get('WEIGHTS', '/nfs/turbo/coe-chaijy-unreplicated/pre-trained-weights').rstrip('/') + '/'
Q3 = dict(on=dict(temperature=.6, top_p=.95, top_k=20), off=dict(temperature=.7, top_p=.8, top_k=20))
M = {'qwen3-8b': dict(path=W + 'Qwen3-8B', **Q3),
     'qwen3.5-9b': dict(path=W + 'Qwen3.5-9B', **Q3),
     'llama3.1-8b': dict(path=W + 'Llama-3.1-8B-Instruct', off=dict(temperature=.6, top_p=.9))}
SH = {'ex': 'dev_F13', 'alt': 'dev_F07'}

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--model', default='qwen3-8b')
    a.add_argument('--sets', nargs='+', default=['dev', 'peer'])
    a.add_argument('--n', type=int, default=0)
    a.add_argument('--seeds', type=int, default=3)
    a.add_argument('--vote', type=int, default=15)
    a.add_argument('--lite', action='store_true')
    a.add_argument('--lora')
    a.add_argument('--chunk', type=int, default=3000)
    a.add_argument('--maxtok', type=int, default=4096)
    a.add_argument('--wthink')
    a.add_argument('--ans', action='store_true')
    a.add_argument('--tag', default='')
    a = a.parse_args()
    m = M[a.model]
    TH = [t for t in ('off', 'on') if t in m]
    T1 = TH[-1]
    WT = a.wthink or T1
    out = f'runs/{a.model}{a.tag}'
    os.makedirs(out, exist_ok=True)


    def rd(f):
        return [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []


    D = [x for s in a.sets for x in (rd(f'data/{s}.jsonl')[:a.n] if a.n else rd(f'data/{s}.jsonl'))]
    dev = rd('data/dev.jsonl')
    PO = {f: [x for c in ('constraint_only', 'preference_only', 'prior_kept') for x in dev if x['fam'] == f and x['cond'] == c]
          for f in SH.values()}
    done = {}
    for x in rd(f'{out}/rec.jsonl'):
        done[(x['id'], x['exp'], x['seed'])] = x
    done = {k: x for k, x in done.items() if x['fin'] != 'length' or x.get('mt', 4096) >= a.maxtok}

    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    tk = AutoTokenizer.from_pretrained(m['path'])
    kw = dict(model=m['path'], dtype='bfloat16', seed=0, gpu_memory_utilization=.9, max_model_len=12288)
    if a.lora:
        kw.update(enable_lora=True, max_lora_rank=64)
    llm = LLM(**kw)
    lr = None
    if a.lora:
        from vllm.lora.request import LoRARequest
        lr = LoRARequest('w', 1, a.lora)


    def gen(q):
        q = [x for x in q if done.get((x['id'], x['exp'], x['seed']), {}).get('prompt') != x['prompt']]
        for i in range(0, len(q), a.chunk):
            g1(q[i:i + a.chunk])


    def g1(q):
        ps, sp = [], []
        for x in q:
            k = dict(enable_thinking=x['think'] == 'on') if 'on' in m else {}
            ps.append(tk.apply_chat_template([dict(role='user', content=x['prompt'])], tokenize=False,
                                             add_generation_prompt=True, **k))
            sp.append(SamplingParams(max_tokens=a.maxtok if x['think'] == 'on' else 768, skip_special_tokens=False,
                                     seed=zlib.crc32(f'{x["id"]}|{x["exp"]}|{x["seed"]}'.encode()), **m[x['think']]))
        lo = [x.get('lora') for x in q]
        rs = [None] * len(q)
        for g in (True, False):
            ix = [i for i in range(len(q)) if bool(lo[i]) == g]
            if ix:
                o = llm.generate([ps[i] for i in ix], [sp[i] for i in ix], lora_request=lr if g else None)
                for i, r in zip(ix, o):
                    rs[i] = r
        with open(f'{out}/rec.jsonl', 'a') as f:
            for x, p, r in zip(q, ps, rs):
                t = re.sub(r'<\|[^|>]*\|>', '', r.outputs[0].text)
                if '</think>' in t:
                    th, o = t.rsplit('</think>', 1)
                elif '<think>' in t or p.rstrip().endswith('<think>'):
                    th, o = t, ''
                else:
                    th, o = '', t
                l = re.findall(r'"label"\s*:\s*"(OPTION_1|OPTION_2|UNKNOWN)"', o)
                x.update(th=th.replace('<think>', '').strip(), out=o.strip(), pred=l[-1] if l else None,
                         nin=len(r.prompt_token_ids), nout=len(r.outputs[0].token_ids),
                         fin=r.outputs[0].finish_reason, mt=a.maxtok)
                done[(x['id'], x['exp'], x['seed'])] = x
                f.write(json.dumps(x, ensure_ascii=False) + '\n')


    def rq(c, e, s, t, p, **k):
        return dict(id=c['id'], set=c['set'], exp=e, seed=s, think=t, prompt=p, **k)


    def po(c):
        return PO[SH['alt'] if c['fam'] == SH['ex'] else SH['ex']]


    S = range(a.seeds)
    FM = ['plain', 'remind', 'struct']
    wl = bool(a.lora)
    q = []
    for c in D:
        for s in S:
            if not a.lite:
                for t in TH:
                    for x in ('direct', 'remind', 'neutral'):
                        q.append(rq(c, f'j_{x}_{t}', s, t, judge(c, x=x)))
                q.append(rq(c, 's1', s, T1, step1(c)))
            else:
                for x in ('direct', 'remind'):
                    q.append(rq(c, f'j_{x}_{T1}', s, T1, judge(c, x=x)))
            q.append(rq(c, 'j_shot', s, T1, judge(c, pool=po(c))))
            for f in FM:
                q.append(rq(c, f'w_{f}', s, WT, write(c, f), lora=wl))
        if not a.lite:
            for s in range(a.seeds, a.vote):
                q.append(rq(c, f'j_remind_{T1}', s, T1, judge(c, x='remind')))
            for b in (40, 160):
                q.append(rq(c, f'w_plain{b}', 0, WT, write(c, 'plain', b), lora=wl))
        if not a.lite or a.ans:
            q.append(rq(c, 'a_full', 0, T1, ans(c)))
    gen(q)

    q = []
    for c in D:
        for s in S:
            if not a.lite:
                q.append(rq(c, 'j_two', s, T1, judge(c, s1=done[(c['id'], 's1', s)]['out'])))
            for f in FM:
                me = done[(c['id'], f'w_{f}', s)]['out']
                for x in ('direct', 'remind'):
                    q.append(rq(c, f'r_{f}_{x}', s, T1, judge(c, me, 'USER MEMORY', x)))
                q.append(rq(c, f'r_{f}_shot', s, T1, judge(c, me, 'USER MEMORY', pool=po(c))))
        if not a.lite:
            for b in (40, 160):
                q.append(rq(c, f'r_plain{b}_direct', 0, T1, judge(c, done[(c['id'], f'w_plain{b}', 0)]['out'], 'USER MEMORY')))
        if not a.lite or a.ans:
            for f in FM:
                q.append(rq(c, f'a_{f}', 0, T1, ans(c, done[(c['id'], f'w_{f}', 0)]['out'], 'USER MEMORY')))
    gen(q)
    print('done', len(done))
    import sys
    import psutil
    sys.stdout.flush()
    for c in psutil.Process().children(recursive=True):
        c.kill()
    os._exit(0)
