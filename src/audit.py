import argparse
import json
import os
import re
import sys
import zlib

W = os.environ.get('WEIGHTS', '/nfs/turbo/coe-chaijy-unreplicated/pre-trained-weights').rstrip('/') + '/'
if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--model', default='qwen3-8b')
    a.add_argument('--judge', default='Qwen3.8-27B-FP8')
    a.add_argument('--sets', nargs='+', default=['test', 'peer', 'dev', 'testlong'])
    a.add_argument('--n', type=int, default=0)
    a = a.parse_args()


    def rd(f):
        return [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []


    G = {x['id']: x for s in a.sets for x in rd(f'data/{s}.jsonl')}
    out = f'runs/{a.model}/audit.jsonl'
    done = {(x['id'], x['exp'], x['seed']) for x in rd(out)}
    q = [x for x in rd(f'runs/{a.model}/rec.jsonl') if x['exp'].startswith('w_') and x['id'] in G
         and (x['id'], x['exp'], x['seed']) not in done]
    if a.n:
        q = q[:a.n]


    def pm(x):
        g = G[x['id']]
        c, o = (g['o1'], g['o2']) if g['chosen'] == 'OPTION_1' else (g['o2'], g['o1'])
        return ('Below is a memory note that an assistant wrote about a user. Answer three questions about what the note '
                'itself says. Judge only the text of the note and do not guess what else might be true.\n\n'
                f'MEMORY NOTE\n{x["out"]}\n\nA: {c}\nB: {o}\n\n'
                'Q1. Does the note say that the user personally likes or prefers A as a matter of taste? Saying only that '
                'the user chose, used, or was required to use A does not count.\n'
                'Q2. Does the note say that the user personally likes or prefers B as a matter of taste?\n'
                'Q3. Does the note give an outside reason for choosing A, such as a rule, a requirement, availability, or '
                'another practical limitation?\n\n'
                'Return only a JSON object like {"q1": "yes", "q2": "no", "q3": "no"}.\n')


    from transformers import AutoTokenizer
    from vllm import LLM, SamplingParams
    tk = AutoTokenizer.from_pretrained(W + a.judge)
    llm = LLM(model=W + a.judge, seed=0, gpu_memory_utilization=.92, max_model_len=8192, max_num_seqs=128)
    ps = [tk.apply_chat_template([dict(role='user', content=pm(x))], tokenize=False, add_generation_prompt=True,
                                 enable_thinking=False) for x in q]
    sp = [SamplingParams(max_tokens=64, temperature=0, seed=zlib.crc32(f'{x["id"]}|{x["exp"]}|{x["seed"]}'.encode()))
          for x in q]
    rs = llm.generate(ps, sp)
    with open(out, 'a') as f:
        for x, r in zip(q, rs):
            t = r.outputs[0].text.split('</think>')[-1]
            m = {k: v for k, v in re.findall(r'"(q[123])"\s*:\s*"(yes|no)"', t.lower())}
            f.write(json.dumps(dict(id=x['id'], set=x['set'], exp=x['exp'], seed=x['seed'], judge=a.judge, raw=t.strip(), **m)) + '\n')
    print('done', len(q))
    import psutil
    sys.stdout.flush()
    for c in psutil.Process().children(recursive=True):
        c.kill()
    os._exit(0)
