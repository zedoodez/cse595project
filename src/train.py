import argparse
import json
import math
import os
import random
import sys
import torch
sys.path.insert(0, 'lib')
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer
from prompts import write

P = os.environ.get('WEIGHTS', '/nfs/turbo/coe-chaijy-unreplicated/pre-trained-weights').rstrip('/') + '/Qwen3-8B'
a = argparse.ArgumentParser()
a.add_argument('--out', default='runs/lora_w')
a.add_argument('--ep', type=int, default=3)
a.add_argument('--lr', type=float, default=1e-4)
a.add_argument('--bs', type=int, default=2)
a.add_argument('--acc', type=int, default=4)
a.add_argument('--r', type=int, default=16)
a = a.parse_args()
random.seed(0)
torch.manual_seed(0)
tk = AutoTokenizer.from_pretrained(P)


def enc(x):
    p = tk.apply_chat_template([dict(role='user', content=write(x, 'plain'))], tokenize=False,
                               add_generation_prompt=True, enable_thinking=False)
    u = tk(p, add_special_tokens=False).input_ids
    v = tk(x['mem'] + '<|im_end|>', add_special_tokens=False).input_ids
    return u + v, [-100] * len(u) + v


E = [enc(json.loads(l)) for l in open('data/train.jsonl')]
print('examples', len(E), 'max len', max(len(x[0]) for x in E), flush=True)
m = AutoModelForCausalLM.from_pretrained(P, dtype=torch.bfloat16, device_map={'': 0})
m = get_peft_model(m, LoraConfig(r=a.r, lora_alpha=2 * a.r, lora_dropout=.05, task_type='CAUSAL_LM',
                                 target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj']))
m.print_trainable_parameters()
w = [p for p in m.parameters() if p.requires_grad]
opt = torch.optim.AdamW(w, lr=a.lr, weight_decay=0)
n = a.ep * math.ceil(len(E) / a.bs / a.acc)
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda t: min((t + 1) / 10, max(0, (n - t) / n)))
m.train()
t, H = 0, []
for e in range(a.ep):
    random.shuffle(E)
    for i in range(0, len(E), a.bs):
        b = E[i:i + a.bs]
        L = max(len(x[0]) for x in b)
        ids = torch.tensor([x[0] + [tk.pad_token_id] * (L - len(x[0])) for x in b]).cuda()
        lab = torch.tensor([x[1] + [-100] * (L - len(x[1])) for x in b]).cuda()
        att = torch.tensor([[1] * len(x[0]) + [0] * (L - len(x[0])) for x in b]).cuda()
        with torch.autocast('cuda', dtype=torch.bfloat16):
            l = m(input_ids=ids, attention_mask=att, labels=lab).loss
        (l / a.acc).backward()
        H.append(dict(step=t, ep=e, loss=l.item()))
        if (i // a.bs + 1) % a.acc == 0 or i + a.bs >= len(E):
            torch.nn.utils.clip_grad_norm_(w, 1.)
            opt.step()
            sch.step()
            opt.zero_grad()
            if t % 10 == 0:
                print(f'step {t}/{n} ep {e} loss {sum(x["loss"] for x in H[-a.acc:]) / a.acc:.4f}', flush=True)
            t += 1
m.save_pretrained(a.out)
json.dump(H, open(a.out + '/loss.json', 'w'))
print('saved', a.out)
