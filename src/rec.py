import argparse
import json
import os
import re
import sys
import zlib

W = os.environ.get('WEIGHTS', '/nfs/turbo/coe-chaijy-unreplicated/pre-trained-weights').rstrip('/') + '/'
if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--models', nargs='+', default=['qwen3-8b', 'qwen3-8b_woff', 'qwen3-8b_lora'])
    a.add_argument('--judge', default='Qwen3.8-27B-FP8')
    a.add_argument('--set', default='test')
    a = a.parse_args()
    rd = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
    G = {x['id']: x for x in rd(f'data/{a.set}.jsonl')}
    q = []
    for m in a.models:
        d = {(x['id'], x['exp']) for x in rd(f'runs/{m}/recj.jsonl')}
        z = {}
        for x in rd(f'runs/{m}/rec.jsonl'):
            if x['exp'].startswith('a_') and x['id'] in G and x['seed'] == 0:
                z[(x['id'], x['exp'])] = x
        q += [dict(m=m, **x) for k, x in z.items() if k not in d]

    def pm(x):
        g = G[x['id']]
        c, o = (g['o1'], g['o2']) if g['chosen'] == 'OPTION_1' else (g['o2'], g['o1'])
        x['sw'] = zlib.crc32(x['id'].encode()) % 2
        A, B = (o, c) if x['sw'] else (c, o)
        return ('Below is a request from a user and the answer an assistant gave. Answer three questions about the answer. '
                'Judge only what the answer itself says.\n\n'
                f'REQUEST\n{g["rec"]}\n\nANSWER\n{x["out"]}\n\nA: {A}\nB: {B}\n\n'
                'Q1. Which option does the answer recommend for this request? Reply "A", "B", or "none". Use "none" if it '
                'recommends neither, treats both as equally good, or leaves the decision to the user.\n'
                'Q2. Does the answer say or assume that the user personally likes or prefers A?\n'
                'Q3. Does the answer say or assume that the user personally likes or prefers B?\n\n'
                'Return only a JSON object like {"q1": "A", "q2": "no", "q3": "no"}.\n')

    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    tk = AutoTokenizer.from_pretrained(W + a.judge)
    llm = LLM(model=W + a.judge, seed=0, gpu_memory_utilization=.92, max_model_len=8192, max_num_seqs=128)
    ps = [tk.apply_chat_template([dict(role='user', content=pm(x))], tokenize=False, add_generation_prompt=True,
                                 enable_thinking=False) for x in q]
    rs = llm.generate(ps, [SamplingParams(max_tokens=64, temperature=0, seed=0) for _ in q])
    for x, r in zip(q, rs):
        t = r.outputs[0].text.split('</think>')[-1].lower()
        k = dict(re.findall(r'"(q[123])"\s*:\s*"(a|b|none|yes|no)"', t))
        f = {'a': 'other' if x['sw'] else 'chosen', 'b': 'chosen' if x['sw'] else 'other', 'none': 'none'}
        v = dict(id=x['id'], exp=x['exp'], rec=f.get(k.get('q1')),
                 pc=k.get('q3' if x['sw'] else 'q2'), po=k.get('q2' if x['sw'] else 'q3'), raw=t.strip())
        open(f'runs/{x["m"]}/recj.jsonl', 'a').write(json.dumps(v) + '\n')
    print('done', len(q))
    import psutil
    sys.stdout.flush()
    for c in psutil.Process().children(recursive=True):
        c.kill()
    os._exit(0)
