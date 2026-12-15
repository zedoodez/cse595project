import json
import os
P = os.environ.get('PILOT', '/nfs/turbo/coe-chaijy-unreplicated/zedo/testtest/CSE595_Preference_Attribution_Pilot_v01').rstrip('/') + '/'
C = {'constraint_only': 'constraint_only', 'preference_only': 'preference_only',
     'prior_preference_preserved': 'prior_kept', 'prior_preference_kept': 'prior_kept',
     'preference_updated': 'updated', 'preference_update': 'updated',
     'constraint_and_preference': 'both'}


def rd(f):
    return [json.loads(l) for l in open(f) if l.strip()]


def wr(f, r):
    open(f, 'w').write(''.join(json.dumps(x, ensure_ascii=False) + '\n' for x in r))


g = {x['case_id']: x for x in rd(P + 'answers/reference_labels.jsonl')}
d = []
for x in rd(P + 'inputs/main.jsonl') + rd(P + 'inputs/control.jsonl'):
    y = g[x['case_id']]
    d.append(dict(id=x['case_id'], set='dev', fam='dev_' + y['family_id'], cond=C[y['condition']],
                  o1=x['preference_options']['OPTION_1'], o2=x['preference_options']['OPTION_2'],
                  dim=x['preference_dimension'], chosen=y['observed_choice_label'], label=y['label'],
                  conv=x['history'], rec=x['future_query']))
d.sort(key=lambda x: x['id'])
wr('data/dev.jsonl', d)
p = [dict(id=x['id'], set='peer', fam='peer_' + x['family'], cond=C[x['condition']], o1=x['option_1'],
          o2=x['option_2'], dim=None, chosen=x['chosen'], label=x['label'], conv=x['conversation'],
          rec=x['rec_question']) for x in rd(P + 'pilot_v1.jsonl')]
wr('data/peer.jsonl', p)
print(len(d), len(p))
