import json
from spec_train import F
from spec_test import F as FT

CD = ['constraint_only', 'preference_only', 'prior_kept', 'updated', 'both']
RS = dict(constraint_only=lambda f: f['con'], preference_only=lambda f: f['pref'], prior_kept=lambda f: f['con'],
          updated=lambda f: f['upd'], both=lambda f: f['con'] + ' ' + f['pref'])


def conv(f, l, cd):
    e, ea = (f['prior'], f['pa']) if cd in ('prior_kept', 'updated') else (f['n'], f['na'])
    rs = RS[cd](f)
    u = [[f['ctx'], f['a1'], e, ea, rs + ' ' + f['pick'], f['ack']],
         [f['ctx'], f['a1'], f['q'], f['a2'], e, ea, f['pick'] + ' ' + rs, f['ack']],
         [f['ctx'], f['a1'], e + ' ' + f['q'], f['a2'], rs, 'Understood.', f['pick'], f['ack']],
         [f['ctx'] + ' ' + e, f['a1'], rs + ' ' + f['q'], f['a2'], f['pick'], f['ack']]][l]
    return [dict(role='assistant' if j % 2 else 'user', content=t) for j, t in enumerate(u)]


def mem(f, cd, v):
    c, o, mc, mk, mr, mp, mo, mu = (f[k] for k in ('c', 'o', 'mc', 'mk', 'mr', 'mp', 'mo', 'mu'))
    ml = mk[0].lower() + mk[1:-1]
    return dict(
        constraint_only=[
            f'{mc} {mk} Reason: {mr}. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer {c} or {o}.',
            f'{mc} {mk} They had to: {mr}. No personal preference between {c} and {o} was stated, so it is unknown.',
            f'{mc} Outside requirement: {mr}. Because of that, {ml}. Personal preference between {c} and {o}: not stated.'],
        preference_only=[
            f'{mc} {mk} Stated personal preference: {c}. The user {mp}. No outside requirement was mentioned.',
            f'{mc} {mk} This was their own taste: the user {mp}. Nothing forced the choice.',
            f'{mc} The user personally prefers {c} over {o}: the user {mp}. {mk}'],
        prior_kept=[
            f'{mc} Stated general preference: {o}. The user {mo}. {mk} This time only because {mr}, an outside requirement. The preference for {o} was not withdrawn.',
            f'{mc} The user personally prefers {o} and {mo}. Still, {ml} because {mr}. That choice was forced and does not show a liking for {c}.',
            f'{mc} {mk} Reason: {mr} (outside requirement). Their own stated preference is {o}: the user {mo}. It still stands.'],
        updated=[
            f'{mc} The user used to prefer {o}, but said this has changed: they now prefer {c}, because {mu}. {mk}',
            f'{mc} {mk} Preference update: earlier the user preferred {o}; they now say they prefer {c}, because {mu}. Current preference: {c}.',
            f'{mc} Current stated preference: {c} (changed from {o}), because {mu}. {mk} No outside requirement was mentioned.'],
        both=[
            f'{mc} {mk} Outside requirement: {mr}. Separately, the user also personally prefers {c}: the user {mp}.',
            f'{mc} {mk} Two reasons were given. Requirement: {mr}. Personal preference: the user {mp}.',
            f'{mc} The user personally prefers {c}: the user {mp}. There was also an outside requirement: {mr}. {mk}'])[cd][v]


ot = {x.lower() for f in FT for x in (f['c'], f['o'])}
assert not ot & {x.lower() for f in F for x in (f['c'], f['o'])}
r = []
for i, f in enumerate(F):
    for j, cd in enumerate(CD):
        for l in range(4):
            m = mem(f, cd, (i + j + l) % 3)
            assert len(m.split()) <= 80, (f['fam'], cd, len(m.split()))
            r.append(dict(id=f'R_{f["fam"]}__{cd}__{l}', set='train', fam='train_' + f['fam'], cond=cd, conv=conv(f, l, cd), mem=m))
open('data/train.jsonl', 'w').write(''.join(json.dumps(y, ensure_ascii=False) + '\n' for y in r))
w = [len(x['mem'].split()) for x in r]
print(len(r), 'mean words', sum(w) / len(w), 'max', max(w))
