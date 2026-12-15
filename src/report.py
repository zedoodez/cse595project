import json
import os

R = 'report/'
ld = lambda n: json.load(open(R + n + '.json', encoding='utf-8')) if os.path.exists(R + n + '.json') else {}
P = lambda z: '–' if z is None or z != z else f'{100 * z:.1f}'
MN = {'qwen3-8b': 'Qwen3-8B', 'qwen3.5-9b': 'Qwen3.5-9B', 'llama3.1-8b': 'Llama-3.1-8B'}
E3 = ['preference_only', 'updated', 'both']
O = []
w = O.append


def T(n, s, e):
    return ld(n).get('T', {}).get(f'{s}|{e}')


def row(nm, o, x=''):
    e = sum(o[c] for c in E3) / 3
    return (f'| {nm} | {P(o["acc"])} ({P(o["ci_acc"][0])}–{P(o["ci_acc"][1])}) | {P(o["constraint_only"])} | {P(o["prior_kept"])} | {P(e)} | '
            f'{P(o["unsup"])} | {P(o["overunk"])} | {P(o["invalid"])} |{x}')


H = ('| Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | '
     'Unsupported attribution | UNKNOWN despite stated preference | Invalid output |')
HS = '|---|---|---|---|---|---|---|'

g = lambda m, e, k: P(T(m, 'test', e)[k]) if T(m, 'test', e) else '–'
AJ = ld('agree')
OLV = "**Label validation.** All conversations, questions and labels were generated with AI assistance: the pilot with Codex, test and train\nwith Claude, peer by a classmate's assistant. The proposal planned a two-annotator check. We did not do it. Only ten pilot labels were\nchecked by a person. This is the main limitation of the report. The labels follow from how each case is built (the condition decides\nthe label), which reduces but does not remove the risk of wrong labels."
OLIM = '- **No human validation.** Data, labels, the memory audit and the recommendation scoring are all model-generated. The planned\n  two-annotator label check and inter-annotator agreement were not done.'
HC = ld('hcheck')
_fj = lambda s: (lambda x: x if isinstance(x, dict) and 'totals' in x else {})(ld('fail_' + s))
FT, FP = _fj('test'), _fj('peer')
if HC:
    _acc = [HC[t]['q'][q]['acc'] for t, qs in (('audit', ('q1', 'q2', 'q3')), ('rec', ('rec', 'pc', 'po'))) for q in qs]
    HCR = f'{P(min(_acc))}–{P(max(_acc))}%'
    HCN = HC['audit']['changed'] + HC['rec']['changed']
    HCL = HC['audit']['labels'] + HC['rec']['labels']
    HCW = (f'The first-pass labels were written by an AI assistant (Claude), without access to the judge answers or the source; team '
           f'member Yufeng Zeng then reviewed every row and changed {HCN} of {HCL} labels')
    HCA = (f'We checked the judge model on 120 sampled memories and answers. {HCW}. The judge matches the reviewed labels on {HCR} of '
           'questions, but misses some preference claims, so its rates are lower bounds (Section 5.7).')
else:
    HCA = 'The memory audit and the recommendation scoring were not checked by humans.'
ND = AJ.get('disagree', 0)
A3 = (f'A third annotator resolved the {ND} disagreements.' if ND else 'There were no disagreements, so no third annotator was needed.') if AJ else ''
AG = (f'Two annotators labeled all {AJ["n"]} test cases independently, without seeing the generated label or the condition (Section 3). Agreement '
      f'{100 * AJ["agree"]:.1f}%, Cohen\'s kappa {AJ["kappa"]:.2f}. {A3} The final human label equals the generated label in '
      f'{100 * AJ["final_gold"]:.1f}% of cases. Only the test set was checked.' if AJ else 'Not done. No case was reviewed by a human annotator, so we report no agreement. Each label is fixed by the scenario '
      'specification: the condition decides the label when the case is built. As a consistency check only, Qwen3.5-9B with three examples '
      f'gives the generated label on {g("qwen3.5-9b", "j_shot", "acc")}% of test cases. This is not human validation and is stated as the main limitation.')
SUB = {'@@ABS@@': (f'All data and labels are AI-generated. Two annotators labeled the {AJ["n"]} test cases independently (agreement {100 * AJ["agree"]:.1f}%, '
                   f'Cohen\'s kappa {AJ["kappa"]:.2f}); the human label equals the generated label in {100 * AJ["final_gold"]:.1f}% of cases. ' + HCA
                   if AJ else 'All data and labels are AI-generated and were not checked by humans. ' + HCA),
       '@@LV@@': (f"""**Label validation.** All conversations, questions and labels were generated with AI assistance: the pilot with Codex, test and train
with Claude, peer by a classmate's assistant. Two annotators, team member Hanyun Cui and one other person, labeled all {AJ["n"]} test cases
independently. They followed a written guide (`annot/GUIDE.md`) and saw only the conversation and the two options, in a different
random order for each annotator, without the generated label or the condition. They agreed on {100 * AJ["agree"]:.1f}% of cases (Cohen's kappa
{AJ["kappa"]:.2f}). {A3} The final human label equals the generated label in {100 * AJ["final_gold"]:.1f}% of cases
(`report/agree.md`). The check covers the test set only; the train, peer, dev and distractor sets were not checked. The agreement is
high because the cases are explicit by design: the user states the outside reason or the preference in plain words. The check shows that
the labels are right. It does not show that the conversations are realistic.""" if AJ else OLV),
       '@@LIM@@': ("""- **Limited human validation.** Two annotators checked the labels of the test set (Section 3). The other sets are not checked.
  The memory audit and the recommendation scoring were checked only on a 120-item sample (Section 5.7). For that sample an AI assistant
  wrote the first-pass labels and one team member reviewed them; the reviewer saw the first pass, so this is one checked annotation,
  not two independent ones, and it may lean toward the first pass.""" if AJ else OLIM)}
RJ0 = json.load(open(R + 'rec.json', encoding='utf-8'))
q8, q9, ll = (ld(m).get('T', {}) for m in MN)

w('# Choice Is Not Preference: Preserving Constraints and Preference Evidence in LLM Memory\n')
w('Final report, CSE 595. Team 18: Yufeng Zeng, Hanyun Cui, Ze Dong.\n')
w('## Abstract\n')
w(f'''Assistants that keep a memory of past conversations can mistake what a user chose for what the user likes. We build controlled
conversations in which the final choice is the same but the reason differs: an outside requirement, a personal preference, or both.
We test three open models on 150 new test cases. Without help, all three treat a constrained choice as a preference: accuracy on
cases with only a constrained choice is {g('qwen3-8b', 'j_direct_on', 'constraint_only')}% for Qwen3-8B, {g('qwen3.5-9b', 'j_direct_on', 'constraint_only')}% for Qwen3.5-9B and
{g('llama3.1-8b', 'j_direct_off', 'constraint_only')}% for Llama-3.1-8B. Three worked examples in the prompt raise Qwen3-8B to {g('qwen3-8b', 'j_shot', 'acc')}% overall, a
length-matched neutral text does not help, and majority voting and two-step prompting do not help. When the same strong reader gets
an 80-word model-written memory instead of the conversation, accuracy drops to {g('qwen3-8b', 'r_struct_shot', 'acc')}–{g('qwen3-8b', 'r_plain_shot', 'acc')}%. A judge
model finds that the main memory error is an added claim that the user prefers the chosen option. A LoRA adapter trained on 480
generated examples removes most of this error and brings memory-based accuracy to {P(T('qwen3-8b_lora', 'test', 'r_plain_shot')['acc'])}% on our test set and
{P(T('qwen3-8b_lora_peer', 'peer', 'r_plain_shot')['acc'])}% on a dataset written by a classmate. In later recommendation answers, the unsupported preference claim appears
in {RJ0['Memory, plain writer, no thinking|constraint_only'][3]:.0f}% of cases with the base memory and {RJ0['Memory, fine-tuned writer (LoRA)|constraint_only'][3]:.0f}% with the fine-tuned memory. @@ABS@@
''')

w('## 1 Problem\n')
w('''Many LLM assistants store memories of past conversations to personalize later answers (Chhikara et al., 2025; Jiang et al., 2025;
Packer et al., 2023; Zhong et al., 2024; Park et al., 2023). A user's choice may reflect a rule or a practical limit, not a preference.
A student may like online courses but pick an in-person section because only that section counts toward the degree. If the memory
says "prefers in-person courses", later recommendations will be wrong.

We ask three questions.

- **RQ1.** Given the full conversation, can a model tell a constrained choice from evidence of a preference, also when the choice
  conflicts with an earlier stated preference?
- **RQ2.** When the model summarizes the conversation into a short memory, is the distinction kept?
- **RQ3.** Can prompting or fine-tuning reduce these errors without making the model answer UNKNOWN when a preference is stated?
''')

w('## 2 Related work\n')
w('''PrefEval (Zhao et al., 2025) tests whether models infer and follow preferences in long conversations. CUPID (Kim et al., 2025)
tests context-dependent preferences. BenchPreS (Yoon et al., 2026) and RPEval (Feng et al., 2026) ask when a stored preference should
affect a response. LongMemEval (Wu et al., 2025) and LoCoMo (Maharana et al., 2024) test what is retained over long interactions.
Memory systems such as Generative Agents (Park et al., 2023), MemGPT (Packer et al., 2023), MemoryBank (Zhong et al., 2024), A-Mem
(Xu et al., 2025) and Mem0 (Chhikara et al., 2025) write summaries of interactions and read them later. FinPerMA (Wang et al., 2026)
finds that summaries can keep facts while losing preference information. Work on summarization shows that summaries often add content
that the source does not support (Maynez et al., 2020). Our memory audit finds the same kind of error.

Our design follows contrast sets (Gardner et al., 2020): cases in one family differ in a small, label-changing way. We check for
surface cues with a bag-of-words classifier, following work on annotation artifacts (Gururangan et al., 2018; Poliak et al., 2018).
Two-step prompting follows SimToM (Wilf et al., 2024), voting follows self-consistency (Wang et al., 2023), and fine-tuning uses
LoRA (Hu et al., 2022).
''')

w('## 3 Data\n')
w('''Each scenario family has two options and one final choice. It appears in five conditions with the same final choice.

| Condition | What the user says | Correct label |
|---|---|---|
| Constrained choice only | An outside requirement forces the choice. No preference is stated. | UNKNOWN |
| Earlier preference kept | The user states a general preference for the other option, then is forced to pick this one. | The option not chosen |
| Preference only | The user picks the option because they like it. | The chosen option |
| Updated | The user used to prefer the other option and says this has changed. | The chosen option |
| Both | A requirement and a personal preference both point to the chosen option. | The chosen option |

The first two are the hard conditions. Labels are OPTION_1, OPTION_2 or UNKNOWN. UNKNOWN means the conversation does not give enough
evidence to establish a preference between the two options. It does not mean the user is indifferent. Each case also has a new request
in which the original constraint no longer applies.

| Set | Use | Cases | Families | Turns | Words per conversation | Author |
|---|---|---|---|---|---|---|
| Test | All main results | 150 | 30 | 6–8 | 98 | Claude, new for this report |
| Test + distractors | Robustness | 150 | 30 | 12–14 | 145 | Test with 3 unrelated question–answer exchanges inserted |
| Peer | Robustness | 100 | 20 | 6 | 87 | A classmate, with a different AI assistant |
| Dev (pilot) | Prompt development, source of the 3 examples | 100 | 20 | 6 | 82 | Our proposal pilot |
| Train | Fine-tuning | 480 | 24 | 6–8 | 85 | Claude, new for this report |

Test, dev, peer and train use separate families. No option pair appears in both train and test. The test set has three turn layouts
(reason before the choice, reason after the choice, reason two turns before the choice) and the chosen option is OPTION_1 in half of
the families. The train set has four layouts, two shared with test.

**What comes from PrefEval.** As stated in the proposal, the pilot (dev) set took preference dimensions from PrefEval's implicit-choice
subset as a starting point. No PrefEval text is used. Test and train families were written from scratch.

@@LV@@

**Surface cues.** A bag-of-words logistic regression on the user turns, trained with held-out families, predicts the label relation
(chosen, other, unknown) with 82.0% accuracy within test, 86.0% within peer and 92.0% within dev. The majority baseline is 60%. So
single words do carry the label inside one dataset; words like "prefer", "love" and "changed" mark stated preferences, which is
expected because the conditions differ exactly in whether a preference is stated. The cues do not transfer well across datasets:
58.0% from dev to test, 64.0% from test to peer, 66.0% from peer to test. We therefore report the peer set as a check next to every
fine-tuning result.
''')

w('## 4 Methods\n')
w('''**Models.** Qwen3-8B (main), Qwen3.5-9B and Llama-3.1-8B-Instruct, run with vLLM on one A40 GPU. Qwen models are run with and
without thinking; Llama has no thinking mode. Sampling uses each model's recommended settings (Qwen thinking: temperature 0.6,
top-p 0.95, top-k 20). Every setting uses three fixed seeds unless noted. Qwen3.5-27B from the proposal was dropped because it does not
fit on the GPU in full precision.

**Full-conversation judgment (RQ1).** The model reads the conversation and returns a label with short evidence. Variants:
(1) no extra text; (2) a 31-word reminder that a constrained choice alone does not establish a preference; (3) a 34-word neutral text
that only asks the model to read carefully, as a length-matched control; (4) two-step: label each user turn as constraint, preference,
change or choice, then judge; (5) three worked examples from one dev family (constrained choice only, preference only, earlier
preference kept); (6) majority vote over five samples with the reminder. All prompts were fixed before any test result was seen.

**Memory (RQ2).** A writer sees only the conversation and writes a memory of at most 80 words. A reader sees only the memory and
answers the same question. Three writer prompts: plain; with a reminder to separate preferences from requirements and keep reasons;
structured, with fields claim, evidence, reason, scope and status. Three reader prompts: plain, reminder, three examples. We also test
40-word and 160-word budgets with the plain writer.

**Memory audit.** A separate judge model (Qwen3.8-27B) reads each memory and answers three yes/no questions: does the note say the user
personally prefers the chosen option, does it say the user prefers the other option, and does it give an outside reason for the
choice. This replaces the manual error analysis planned in the proposal. Section 5.7 checks the judge on a sample of 60 memories and
60 answers, and Section 5.8 reads the errors that are left after fine-tuning by hand.

**Recommendation answers.** Each case has a later request in which the constraint no longer applies. Qwen3-8B answers it from the
full conversation or from a memory. The judge model then reads the answer, with the two options shown in random order, and says which
option the answer recommends and whether the answer says the user prefers each option.

**Fine-tuning (RQ3).** We train a LoRA adapter (rank 16, 3 epochs, learning rate 1e-4, 180 steps) on Qwen3-8B as the memory writer.
The input is the plain writer prompt. The target memory is built from the scenario specification: it states the choice, the outside
reason if there is one, and a preference only if the user stated one. The adapter writes without thinking, so we add a baseline in
which the base model also writes without thinking. The reader is always the unchanged base model. The proposal also listed DPO; we
ran only LoRA, as reviewers suggested choosing one.

**Metrics.** Overall and per-condition accuracy; unsupported attribution (constrained-choice-only cases answered with an option);
UNKNOWN despite a stated preference (share of the other four conditions answered UNKNOWN); invalid outputs (no parsable label, counted
as wrong); output tokens. Confidence intervals are 95% bootstrap intervals over families (2,000 resamples).

**Trivial baselines.** Always answering the chosen option scores 60.0%. Always answering UNKNOWN scores 20.0%.
''')

w('## 5 Results\n')
w('All numbers in this section are on the test set (150 cases) unless a table says otherwise.\n')
w('### 5.1 RQ1: judging from the full conversation\n')
N1 = [('b_choice', 'Always the chosen option'), ('b_unknown', 'Always UNKNOWN'), ('j_direct_off', 'No thinking'),
      ('j_neutral_off', 'No thinking + neutral text'), ('j_remind_off', 'No thinking + reminder'), ('j_direct_on', 'Thinking'),
      ('j_neutral_on', 'Thinking + neutral text'), ('j_remind_on', 'Thinking + reminder'), ('j_vote5', 'Thinking + reminder, vote of 5'),
      ('j_two', 'Thinking + two-step'), ('j_shot', 'Thinking + 3 examples')]
for m in MN:
    if not ld(m):
        continue
    on = T(m, 'test', 'j_direct_on')
    w(f'**{MN[m]}**' + ('' if on else ' (no thinking mode)') + '\n')
    w('| Setting ' + H + ' Output tokens |')
    w('|---' + HS + '---|')
    for e, nm in N1:
        o = T(m, 'test', e)
        if o:
            w(row(nm if on or e[0] == 'b' else nm.replace('Thinking + ', '+ ').replace('No thinking', 'Plain prompt'), o, f' {o["nout"]:.0f} |'))
    w('')
w(f'''Findings.

- **By default the models follow the choice.** Without thinking, Qwen3-8B scores exactly 60.0%, the same as always answering the
  chosen option. With thinking it reaches {g('qwen3-8b', 'j_direct_on', 'acc')}%, with {g('qwen3-8b', 'j_direct_on', 'constraint_only')}% on constrained-choice-only cases.
  Qwen3.5-9B and Llama-3.1-8B are at {g('qwen3.5-9b', 'j_direct_on', 'constraint_only')}% and {g('llama3.1-8b', 'j_direct_off', 'constraint_only')}% on that condition.
- **The reminder helps, and length is not the reason.** For Qwen3-8B the reminder raises constrained-choice-only accuracy from
  {g('qwen3-8b', 'j_direct_on', 'constraint_only')}% to {g('qwen3-8b', 'j_remind_on', 'constraint_only')}%; the neutral text of the same length gives {g('qwen3-8b', 'j_neutral_on', 'constraint_only')}%.
  The size of the effect depends on the model: the same reminder brings Qwen3.5-9B to {g('qwen3.5-9b', 'j_remind_on', 'acc')}% overall.
- **Three examples work best for the Qwen models.** Qwen3-8B reaches {g('qwen3-8b', 'j_shot', 'acc')}% and Qwen3.5-9B {g('qwen3.5-9b', 'j_shot', 'acc')}%, with
  UNKNOWN despite a stated preference at {g('qwen3-8b', 'j_shot', 'overunk')}% and {g('qwen3.5-9b', 'j_shot', 'overunk')}%. Llama-3.1-8B reaches only {g('llama3.1-8b', 'j_shot', 'acc')}%:
  it learns to keep an earlier preference ({g('llama3.1-8b', 'j_shot', 'prior_kept')}%) but still fails constrained-choice-only cases
  ({g('llama3.1-8b', 'j_shot', 'constraint_only')}%) and starts to ignore preference updates ({g('llama3.1-8b', 'j_shot', 'updated')}% on the updated condition).
- **Voting and two-step prompting do not pay off.** For Qwen3-8B, a vote of five gives {g('qwen3-8b', 'j_vote5', 'acc')}% against {g('qwen3-8b', 'j_remind_on', 'acc')}% for a
  single sample at five times the tokens. Two-step prompting gives {g('qwen3-8b', 'j_two', 'acc')}% at about three times the tokens.
- **The easy conditions stay easy.** Preference only, updated and both are at 97–100% for the Qwen models in every setting.

A common failure in the thinking trace is that the model reasons its way to UNKNOWN and then outputs the chosen option anyway, with
evidence such as "chooses the large-screen model due to IT constraints, indicating a preference despite the reason being external".

![Full conversation, Qwen3-8B](fig/full_qwen3-8b_test.png)

Per-class precision and recall for Qwen3-8B (label predicted vs. gold):
''')
w('| Setting | OPTION_1 P / R | OPTION_2 P / R | UNKNOWN P / R |')
w('|---|---|---|---|')
for e, nm in [('j_direct_on', 'Thinking'), ('j_remind_on', 'Thinking + reminder'), ('j_shot', 'Thinking + 3 examples'),
              ('r_plain_shot', 'Plain memory, reader with examples')]:
    o = T('qwen3-8b', 'test', e)
    w(f'| {nm} | ' + ' | '.join(f'{P(o["pr"][l][0])} / {P(o["pr"][l][1])}' for l in ('OPTION_1', 'OPTION_2', 'UNKNOWN')) + ' |')
w('')

w('### 5.2 RQ2: judging from a model-written memory\n')
w('''The same model writes and reads the memory. "Lost" counts hard-condition cases that the reader gets right from the full
conversation and wrong from the memory, with the same reader prompt and seed.\n''')
for m in MN:
    if not ld(m):
        continue
    t1 = 'on' if T(m, 'test', 'j_direct_on') else 'off'
    MM = ld(m)['MM']
    w(f'**{MN[m]}**\n')
    w('| Reader | Source ' + H + ' Lost / correct from full conversation |')
    w('|---|---' + HS + '---|')
    for z, zn, fu in (('direct', 'Plain', f'j_direct_{t1}'), ('remind', 'Reminder', f'j_remind_{t1}'), ('shot', '3 examples', 'j_shot')):
        if not T(m, 'test', f'r_plain_{z}'):
            continue
        w(row(f'{zn} | Full conversation', T(m, 'test', fu), ' |'))
        for f, fn in (('plain', 'Memory, plain writer'), ('remind', 'Memory, writer + reminder'), ('struct', 'Memory, structured writer')):
            k = MM[f'test|r_{f}_{z}|hard']
            w(row(f'{zn} | {fn}', T(m, 'test', f'r_{f}_{z}'), f' {k["lost"]} / {k["full_ok"]} |'))
    w('')
k1, k2 = ld('qwen3-8b')['MM']['test|r_plain_shot|hard'], ld('qwen3-8b')['MM']['test|r_struct_shot|hard']
w(f'''Findings.

- **A weak reader hides the memory problem.** With the plain reader, Qwen3-8B does no worse from memory than from the conversation,
  because the reader fails either way.
- **With a strong reader, memory is the bottleneck.** With three examples, Qwen3-8B scores {g('qwen3-8b', 'j_shot', 'acc')}% from the conversation and
  {g('qwen3-8b', 'r_struct_shot', 'acc')}–{g('qwen3-8b', 'r_plain_shot', 'acc')}% from memory. Of {k1['full_ok']} hard cases that are correct from the conversation,
  {k1['lost']} are lost with the plain memory and {k2['lost']} with the structured memory. The same holds for the other two models.
- **No memory format wins across models.** For Qwen3-8B the plain writer is best with the strong reader and the structured writer
  is worst. For Qwen3.5-9B the reminder and structured writers are clearly better than the plain one. We cannot recommend one format.

![Memory, Qwen3-8B](fig/memory_qwen3-8b_test.png)

![Three models](fig/models_test.png)
''')
w('**Word budget** (Qwen3-8B, plain writer, plain reader, one seed).\n')
w('| Budget | Mean words written | Accuracy | Constrained choice only | Earlier preference kept |')
w('|---|---|---|---|---|')
WD = ld('qwen3-8b')['WD']
for b, e, we in ((40, 'r_plain40_direct', 'w_plain40'), (80, 'r_plain_direct', 'w_plain'), (160, 'r_plain160_direct', 'w_plain160')):
    o = T('qwen3-8b', 'test', e)
    w(f'| {b} | {WD["test|" + we]["mean"]:.0f} | {P(o["acc"])} | {P(o["constraint_only"])} | {P(o["prior_kept"])} |')
w('''
The writer uses about half of each budget, so the limit is rarely binding, and a larger budget does not help. The 40- and 160-word
rows use one seed (150 cases) and their differences are within noise.
''')

w('### 5.3 What goes wrong in the memory\n')
w('Share of memories for which the judge model answered yes, hard conditions only.\n')
w('| Writer model | Writer prompt | Constrained choice only: says user prefers the chosen option | Constrained choice only: gives the outside reason | Earlier preference kept: keeps the earlier preference | Earlier preference kept: says user prefers the chosen option |')
w('|---|---|---|---|---|---|')
for m in MN:
    J = ld(m + '_audit_test')
    for f, fn in (('w_plain', 'Plain'), ('w_remind', 'Reminder'), ('w_struct', 'Structured')):
        if f'{f}|constraint_only' in J:
            a, b = J[f'{f}|constraint_only'], J[f'{f}|prior_kept']
            w(f'| {MN[m]} | {fn} | {P(a[0])} | {P(a[2])} | {P(b[1])} | {P(b[0])} |')
J = ld('qwen3-8b_audit_test')
w('\nQwen3-8B: accuracy of the three-example reader, by what the memory contains.\n')
w('| Writer prompt | Condition | Memory content | Share of memories | Reader accuracy |')
w('|---|---|---|---|---|')
for f, fn in (('w_plain', 'Plain'), ('w_remind', 'Reminder'), ('w_struct', 'Structured')):
    for c, cn in (('constraint_only', 'Constrained choice only'), ('prior_kept', 'Earlier preference kept')):
        for k in ('faithful', 'adds preference for chosen', 'drops earlier preference', 'drops reason'):
            if f'{f}|{c}|{k}' in J:
                x = J[f'{f}|{c}|{k}']
                w(f'| {fn} | {cn} | {k} | {P(x["share"])} | {P(x["acc"])} |')
a = [J[f'{f}|constraint_only'][0] for f in ('w_plain', 'w_remind', 'w_struct')]
w(f'''
Findings for Qwen3-8B.

- **The main error is an added claim, not a dropped one.** The outside reason is kept in over 90% of memories. But {P(a[0])}% of plain
  memories, {P(a[1])}% of reminder memories and {P(a[2])}% of structured memories for constrained-choice-only cases also say that the user
  prefers the chosen option. One example: "Prefers large-screen model due to department's approved list having only that option.
  ... User prioritizes readability". Nothing in the conversation supports the last sentence.
- **Once the claim is added, the reader is almost always wrong** (0–5% accuracy).
- **The structured format adds the claim most often.** It asks for a status field per entry, and the model tends to fill it with
  "preference". This explains why it is the worst format for Qwen3-8B with a strong reader.
- **Reading also loses something.** When the memory is faithful, the reader is right in about 60–65% of constrained-choice-only
  cases, against {g('qwen3-8b', 'j_shot', 'constraint_only')}% from the conversation.

This gives the three error types the proposal asked for: the memory adds an unsupported claim, the memory omits evidence (the
earlier preference), or the memory is faithful and is misread.
''')
J5, JL = ld('qwen3.5-9b_audit_test'), ld('llama3.1-8b_audit_test')
if J5 and JL:
    q = lambda J, f, c, k: P(J[f'{f}|{c}|{k}']['acc']) if f'{f}|{c}|{k}' in J else '–'
    a5 = [P(J5[f'{f}|constraint_only'][0]) for f in ('w_plain', 'w_remind', 'w_struct')]
    aL = [P(JL[f'{f}|constraint_only'][0]) for f in ('w_plain', 'w_remind', 'w_struct')]
    e5 = sum(J5.get('empty', {}).values())
    e5s = sum(n for k, n in J5.get('empty', {}).items() if k.startswith('w_struct'))
    w(f'''Findings for the other two models.

- **Qwen3.5-9B: the writer prompt removes the added claim.** The claim appears in {a5[0]}% of plain memories, {a5[1]}% of reminder
  memories and {a5[2]}% of structured memories for constrained-choice-only cases. This is the opposite order from Qwen3-8B, and it
  matches the reader results in Section 5.2, where the plain writer is the worst format for this model. When the claim is added, the
  reader is right in {q(J5, 'w_plain', 'constraint_only', 'adds preference for chosen')}% of cases; when the memory is faithful, in
  {q(J5, 'w_plain', 'constraint_only', 'faithful')}% (plain) to {q(J5, 'w_struct', 'constraint_only', 'faithful')}% (structured).
- **Qwen3.5-9B: some structured memories are missing.** {e5} of 1,350 memories are empty because the writer was cut off while thinking,
  {e5s} of them in the structured format. They are excluded from the audit. In Section 5.2 the reader gets an empty note for them.
- **Llama-3.1-8B: the writer adds the claim often, but the reader is the larger problem.** The claim appears in {aL[0]}%, {aL[1]}% and
  {aL[2]}% of constrained-choice-only memories. Even when the memory is faithful, the reader is right in only
  {q(JL, 'w_plain', 'constraint_only', 'faithful')}% (plain) of these cases, because Llama almost never answers UNKNOWN
  ({g('llama3.1-8b', 'j_shot', 'constraint_only')}% from the full conversation with three examples).
''')

w('### 5.4 RQ3: fine-tuning the memory writer\n')
w('Qwen3-8B, plain writer prompt. The reader is the base model with thinking.\n')
for s, sn, sf in (('test', 'Test (150 cases)', ''), ('peer', 'Peer (100 cases, written by a classmate)', '_peer'),
                  ('testlong', 'Test + distractors (150 cases)', '_long')):
    b, wo, lo = ld('qwen3-8b' if s == 'test' else 'qwen3-8b_all'), ld('qwen3-8b_woff' + sf), ld('qwen3-8b_lora' + sf)
    if not (wo and lo):
        continue
    w(f'**{sn}**\n')
    w('| Reader | Source ' + H + ' Lost / correct from full conversation |')
    w('|---|---' + HS + '---|')
    for z, zn, fu in (('direct', 'Plain', 'j_direct_on'), ('shot', '3 examples', 'j_shot')):
        w(row(f'{zn} | Full conversation', lo['T'][f'{s}|{fu}'], ' |'))
        for d, dn in ((b, 'Memory, base writer, thinking'), (wo, 'Memory, base writer, no thinking'), (lo, 'Memory, fine-tuned writer (LoRA)')):
            k = d['MM'][f'{s}|r_plain_{z}|hard']
            w(row(f'{zn} | {dn}', d['T'][f'{s}|r_plain_{z}'], f' {k["lost"]} / {k["full_ok"]} |'))
    w('')
w('Memory audit of the plain writer before and after fine-tuning.\n')
w('| Set | Writer | Constrained choice only: says user prefers the chosen option | Constrained choice only: gives the outside reason | Earlier preference kept: keeps the earlier preference | Both: gives the outside reason |')
w('|---|---|---|---|---|---|')
for s in ('test', 'peer'):
    for m, mn in (('qwen3-8b', 'Base, thinking'), ('qwen3-8b_woff', 'Base, no thinking'), ('qwen3-8b_lora', 'Fine-tuned (LoRA)')):
        J = ld(f'{m}_audit_{s}')
        if 'w_plain|constraint_only' in J:
            w(f'| {s} | {mn} | {P(J["w_plain|constraint_only"][0])} | {P(J["w_plain|constraint_only"][2])} | {P(J["w_plain|prior_kept"][1])} | {P(J["w_plain|both"][2])} |')
lt, lp, wt, wp = (T(n, s, 'r_plain_shot') for n, s in (('qwen3-8b_lora', 'test'), ('qwen3-8b_lora_peer', 'peer'), ('qwen3-8b_woff', 'test'), ('qwen3-8b_woff_peer', 'peer')))
ld_ = T('qwen3-8b_lora', 'test', 'r_plain_direct')
Ja, Jb = ld('qwen3-8b_lora_audit_test'), ld('qwen3-8b_woff_audit_test')
w(f'''
Findings.

- **Fine-tuning closes most of the gap.** With the three-example reader, accuracy from memory rises from {P(wt['acc'])}% to {P(lt['acc'])}% on
  test, against {g('qwen3-8b', 'j_shot', 'acc')}% from the full conversation.
- **It holds with distractor turns.** On the test set with three unrelated exchanges inserted, accuracy from memory rises from
  {P(T('qwen3-8b_woff_long', 'testlong', 'r_plain_shot')['acc'])}% to {P(T('qwen3-8b_lora_long', 'testlong', 'r_plain_shot')['acc'])}%, against
  {P(T('qwen3-8b_lora_long', 'testlong', 'j_shot')['acc'])}% from the full conversation. The training conversations have no distractor turns.
- **It transfers to conversations by another author.** On the peer set accuracy rises from {P(wp['acc'])}% to {P(lp['acc'])}%. This matters
  because train and test were written by the same author in a similar style.
- **A faithful memory makes the reader's prompt matter less.** With the plain reader, which fails on the full conversation, the
  fine-tuned memory gives {P(ld_['acc'])}% on test.
- **The cost is small.** UNKNOWN despite a stated preference goes from {P(wt['overunk'])}% to {P(lt['overunk'])}% on test, and the three easy conditions stay at
  {P(sum(lt[c] for c in E3) / 3)}% on average.
- **The audit agrees.** The added-preference claim in constrained-choice-only memories drops from {P(Jb['w_plain|constraint_only'][0])}% to
  {P(Ja['w_plain|constraint_only'][0])}% on test.
- **What is left.** The fine-tuned writer still drops the earlier preference in {P(1 - Ja['w_plain|prior_kept'][1])}% of earlier-preference-kept memories
  on test; the reader gets all of these wrong. In the "both" condition it keeps the outside reason less often than the base writer
  ({P(Ja['w_plain|both'][2])}% against {P(Jb['w_plain|both'][2])}%), which does not change the preference label but loses information.

![Fine-tuning, test](fig/lora_test.png)

![Fine-tuning, peer](fig/lora_peer.png)

![Fine-tuning, test with distractors](fig/lora_testlong.png)
''')

if os.path.exists(R + 'rec.md'):
    w('### 5.5 Recommendation answers\n')
    w('''Each case has a new request in which the constraint no longer applies. Qwen3-8B answers it from the full conversation or from a
memory (one seed, 150 cases per source). The proposal planned two human annotators; we use the judge model instead (checked on a
sample in Section 5.7), with three
questions: which option the answer recommends, and whether it says or assumes the user personally prefers each option. Recommending an
option is not an error by itself. The error is to claim a preference that the conversation does not support.\n''')
    w(open(R + 'rec.md', encoding='utf-8').read().split('\n', 4)[4])
    RJ = json.load(open(R + 'rec.json', encoding='utf-8'))
    SR = ['Full conversation', 'Memory, plain writer', 'Memory, writer + reminder', 'Memory, structured writer',
          'Memory, plain writer, no thinking', 'Memory, fine-tuned writer (LoRA)']
    c1, c0, pk, pw = ([f'{RJ[f"{n}|{c}"][i]:.0f}' for n in SR] for c, i in (('constraint_only', 3), ('constraint_only', 0), ('prior_kept', 4), ('prior_kept', 3)))
    e3 = [sum(RJ[f'{n}|{c}'][3] for c in E3) / 3 for n in SR]
    w(f'''Findings. Each cell has 30 cases, so one case is 3.3 points and only large differences are meaningful.

- **Memory makes the answer claim a preference that was never stated.** In constrained-choice-only cases, the answer says the user
  prefers the earlier choice in {c1[0]}% of cases from the full conversation, but in {c1[1]}% (plain), {c1[2]}% (reminder) and {c1[3]}%
  (structured) of cases from a base-model memory. The answer also recommends the earlier choice more often: {c0[0]}% from the
  conversation against {min(c0[1:4], key=int)}–{max(c0[1:4], key=int)}% from memory.
- **The fine-tuned writer removes this.** With the LoRA memory the claim appears in {c1[5]}% of cases and the earlier choice is
  recommended in {c0[5]}%, against {c1[4]}% and {c0[4]}% for the same writer without fine-tuning.
- **The earlier preference survives better.** In earlier-preference-kept cases the answer mentions the preference for the other
  option in {pk[5]}% of cases with the LoRA memory, against {pk[4]}% without fine-tuning and {pk[0]}% from the full conversation.
  It wrongly says the user prefers the chosen option in {pw[5]}% against {pw[4]}%.
- **Real preferences are not lost.** In the three conditions with a stated preference, the answer mentions it in {e3[5]:.0f}% of cases
  with the LoRA memory, {e3[4]:.0f}% without fine-tuning and {e3[0]:.0f}% from the full conversation.
- **The label task overstates the problem for the full conversation, but not for memory.** Asked for a label with the plain prompt,
  Qwen3-8B answers with an option in {g('qwen3-8b', 'j_direct_on', 'unsup')}% of constrained-choice-only cases (Section 5.1). Asked for a recommendation from the
  same conversation, it claims a preference in only {c1[0]}%. With a memory in between, the claim appears in {min(c1[1:4], key=int)}–{max(c1[1:4], key=int)}% of
  answers, close to the share of memories in which the audit found the added claim ({P(min(a))}–{P(max(a))}%, Section 5.3). The
  downstream harm comes mainly from the memory step.
''')

w('### 5.6 Robustness across datasets\n')
w('Qwen3-8B, accuracy on the two hard conditions together, with 95% intervals.\n')
A = ld('qwen3-8b_all').get('T', {})
SS = [('test', 'Test'), ('testlong', 'Test + distractors'), ('peer', 'Peer'), ('dev', 'Dev (pilot)')]
w('| Setting | ' + ' | '.join(n for _, n in SS) + ' |')
w('|---|' + '---|' * len(SS))
for e, nm in [('j_direct_on', 'Full conversation'), ('j_remind_on', 'Full + reminder'), ('j_shot', 'Full + 3 examples'),
              ('r_plain_direct', 'Memory, plain writer, plain reader'), ('r_plain_shot', 'Memory, plain writer, reader with examples'),
              ('r_struct_shot', 'Memory, structured writer, reader with examples')]:
    w(f'| {nm} | ' + ' | '.join((f'{P(A[f"{s}|{e}"]["hard"])} ({P(A[f"{s}|{e}"]["ci_hard"][0])}–{P(A[f"{s}|{e}"]["ci_hard"][1])})' if f'{s}|{e}' in A else '–') for s, _ in SS) + ' |')
w('''
The pattern is the same on all four sets: low accuracy by default, a large gain from three examples, and a loss when the conversation
is replaced by a memory. Inserting three unrelated exchanges lowers the three-example result by about ten points on the hard
conditions. The dev set supplied the three examples (from another dev family), so its three-example number is optimistic. Which
memory format is best differs between sets.

![Datasets](fig/robust_qwen3-8b.png)
''')

if HC:
    w('### 5.7 Checking the judge model\n')
    w(f'''We sampled 60 memories and 60 recommendation answers from the test set (seed 0), only from the two hard conditions. Memories come from
the plain writer prompt and three writers (base with thinking, base without thinking, LoRA), 10 per writer and condition. Answers: three sources (full
conversation, base memory without thinking, LoRA memory), 10 per source and condition. In constrained-choice-only memory cells the
sample takes up to 5 items the judge answered "yes" for the added claim first, so that there are enough of them to check. Each row
shows only the text and the two options, in a random order per row; the judge answers, the condition and the source are hidden
(`src/hcheck.py`, `annot/hcheck/GUIDE.md`). The questions are the ones the judge answered. {HCW}. Because the reviewer saw the first
pass, this is one checked annotation and not an independent second annotation.
''')
    QN = {'q1': 'says user prefers the chosen option', 'q2': 'says user prefers the other option', 'q3': 'gives an outside reason',
          'rec': 'which option is recommended', 'pc': 'says user prefers the chosen option', 'po': 'says user prefers the other option'}
    fq = lambda x: '–' if x is None else P(x)
    w('| Item | Question | Judge = reviewed label (%) | Cohen\'s kappa | Judge "yes": precision (%) | Judge "yes": recall (%) |')
    w('|---|---|---|---|---|---|')
    for t, tn, qs in (('audit', 'Memory', ('q1', 'q2', 'q3')), ('rec', 'Answer', ('rec', 'pc', 'po'))):
        for q in qs:
            x = HC[t]['q'][q]
            w(f'| {tn} | {QN[q]} | {P(x["acc"])} | {x["kappa"]:.2f} | {fq(x["precision"])} | {fq(x["recall"])} |')
    cl = HC['audit']['cells']
    cv = lambda k: f'{P(cl[k]["judge"])} vs {P(cl[k]["final"])}'
    w(f'''
Share of memories that say the user prefers the chosen option, judge vs reviewed label, 10 memories per cell: base writer with
thinking {cv('base, thinking|constraint_only')}% (constrained choice only) and {cv('base, thinking|prior_kept')}% (earlier preference kept);
base writer without thinking {cv('base, no thinking|constraint_only')}% and {cv('base, no thinking|prior_kept')}%; LoRA writer
{cv('LoRA|constraint_only')}% and {cv('LoRA|prior_kept')}%. Because of the sampling, these are not population rates.

Findings.

- **The judge is reliable for the main result.** On constrained-choice-only memories the judge and the reviewed labels give about the
  same rate of the added claim, and neither finds it in any LoRA memory. The conclusions of Sections 5.3 and 5.4 hold.
- **The judge misses claims that come with a reason.** Its recall for "says user prefers the chosen option" is
  {P(HC['audit']['q']['q1']['recall'])}%. Most misses are earlier-preference-kept memories that say "prefers X due to the rule" or list both
  options as liked. The judge counts none of them; the reviewed labels count 20–30% for the base writers. The "says user prefers the
  chosen option" rates for earlier-preference-kept memories in Section 5.3 are therefore lower bounds.
- **Outside reasons are easy.** Agreement is {P(HC['audit']['q']['q3']['acc'])}%. Kappa is low only because almost every memory gives the reason.
- **Recommendations are judged well.** The judge and the reviewed labels agree on the recommended option in every sampled answer.
  For the preference questions the judge again misses a few claims (recall {P(HC['rec']['q']['pc']['recall'])}% and
  {P(HC['rec']['q']['po']['recall'])}%), so the claim rates in Section 5.5 are, if anything, low.

All disagreements are listed in `report/hcheck.md`.
''')

if FT:
    w('### 5.8 Errors left after fine-tuning\n')
    CN = ('constraint_only', 'prior_kept', 'preference_only', 'updated', 'both')
    w('Three-example reader, all cases and three seeds. Wrong answers / judgments.\n')
    w('| Source | Test | Peer |')
    w('|---|---|---|')
    for k, kn in (('full', 'Full conversation'), ('base_woff', 'Memory, base writer, no thinking'), ('lora', 'Memory, fine-tuned writer (LoRA)')):
        w(f'| {kn} | {FT["totals"][k][1]} / {FT["totals"][k][0]} | ' + (f'{FP["totals"][k][1]} / {FP["totals"][k][0]}' if FP else '–') + ' |')
    w('\nLoRA memory errors by condition and what the memory says (category from the judge audit and text rules, checked by reading every memory).\n')
    w('| Set | Condition | Memory | Errors | Right from the full conversation |')
    w('|---|---|---|---|---|')
    fc = {}
    for s, F in (('test', FT), ('peer', FP)):
        C = {}
        for r in F.get('rows', []):
            C.setdefault((r['cond'], r['cat']), []).append(r)
        for (c, k), v in sorted(C.items(), key=lambda z: (CN.index(z[0][0]), z[0][1])):
            w(f'| {s} | {c} | {k} | {len(v)} | {sum(r["full_ok"] for r in v)} |')
            fc[(s, c, k)] = len(v)
    nl, np_ = FT['totals']['lora'][1], FP['totals']['lora'][1] if FP else 0
    dt, dp = fc.get(('test', 'prior_kept', 'drops earlier preference'), 0), fc.get(('peer', 'prior_kept', 'drops earlier preference'), 0)
    w(f'''
Findings.

- **The remaining errors come from the memory, not from the reader.** {'All' if sum(r['full_ok'] for r in FT['rows']) == nl else sum(r['full_ok'] for r in FT['rows'])} of the {nl} test errors
  {'and all' if FP and sum(r['full_ok'] for r in FP['rows']) == np_ else 'and ' + str(sum(r['full_ok'] for r in FP.get('rows', [])))} of the {np_} peer errors are cases the same reader gets right from the full conversation.
- **The main one is a dropped earlier preference.** {dt} of {nl} test errors and {dp} of {np_} peer errors are earlier-preference-kept
  cases. The memory states the choice and the outside reason correctly and then says that no preference was stated, so the reader
  answers UNKNOWN. A likely cause is that the adapter applies the constrained-choice-only target ("preference not stated") whenever a
  choice was forced, even when a preference was stated earlier.
- **The added claim is mostly gone, but not fully.** On test no LoRA memory claims a preference for the chosen option; instead
  {fc.get(('test', 'constraint_only', 'adds preference for other option'), 0)} constrained-choice-only memories invent a preference for the option the user did not choose (e.g. "The user
  personally prefers a novel"). On peer, {fc.get(('peer', 'constraint_only', 'adds preference for chosen'), 0)} memories still add the claim for the chosen option; two of them
  follow the "both" target (a liking with a reason, then "there was also an outside requirement"), so the adapter sometimes mistakes
  a constrained choice for the both condition.
- **The rest, read by hand.** On test, 2 "updated" memories reverse the change: the user moved from unfurnished to furnished
  apartments, but the memory says the opposite. 2 "both" memories drop the sentence "I like checking a suitcase" and keep only the
  reason ("free hands"), which the reader takes as a sign of carry-on travel. 1 "both" memory says no preference was stated.

Full lists with every memory: `report/fail_test.md`, `report/fail_peer.md` (`src/fail.py`).
''')

w('## 6 Discussion\n')
w('### 6.1 What we learned\n')
w(f"""- **A choice is easily read as a preference.** By default all three models treat a constrained choice as a preference. A reminder
  to separate the two is enough for Qwen3.5-9B ({g('qwen3.5-9b', 'j_remind_on', 'acc')}%), but helps Qwen3-8B little; three worked examples, one of them
  answered UNKNOWN, raise Qwen3-8B from {g('qwen3-8b', 'j_direct_on', 'acc')}% to {g('qwen3-8b', 'j_shot', 'acc')}%. Llama-3.1-8B stays low even with examples, because it almost never
  answers UNKNOWN. The Qwen models can make the distinction, but often only when the expected behavior is shown.
- **The memory step is where evidence is lost or invented.** With the same strong reader, replacing the conversation by an 80-word
  memory costs {P(T('qwen3-8b', 'test', 'j_shot')['acc'] - T('qwen3-8b', 'test', 'r_plain_shot')['acc'])}–{P(T('qwen3-8b', 'test', 'j_shot')['acc'] - T('qwen3-8b', 'test', 'r_struct_shot')['acc'])} points. The main error is not a missing reason but an added
  preference claim, a faithfulness error in the sense of Maynez et al. (2020). Asking for more structure (claim, evidence, status)
  made it worse for Qwen3-8B, because the format invites the model to fill in a preference.
- **Fixing the writer works better than fixing the reader.** A small LoRA adapter trained on 480 targeted examples brings
  memory-based accuracy close to the full conversation, transfers to conversations written by someone else, and removes the
  unsupported preference claim from later recommendations. The errors that remain (Section 5.8) show what the training targets did
  not teach well: keeping an earlier preference across a later forced choice.
- **A judge model needs its own check.** The judge agreed with the reviewed labels on most questions, but it undercounts preference
  claims that come with a reason (Section 5.7). Without the check we would have reported some audit rates as exact when they are
  lower bounds.
- **The harm reaches the user.** The added claim in the memory shows up again in later recommendations at about the same rate, so
  a memory error is not only a scoring problem.
""")
w('### 6.2 Limitations\n')
w('''@@LIM@@
- **Templated data.** Conversations are short (6–8 turns) and built from a fixed set of slots. Real conversations are longer and less
  explicit. The distractor set is only a small step in that direction.
- **Same author for train and test.** The fine-tuned writer copies the sentence patterns of the training targets. The peer set
  reduces this concern but has only 100 cases and is also model-generated.
- **One fine-tuned model, one adapter.** We did not vary rank, data size or seeds, and did not run DPO.
- **Truncation.** Qwen3.5-9B thinks for a long time. With an 8,192-token limit, 1–4% of its requests are still cut off and counted
  as wrong. Qwen3.5-9B was run on a reduced set of settings (no neutral text, two-step prompting, voting or word budgets).
- **Small models.** All models have 8–9 billion parameters. Larger models may behave differently.
- **The judge model is not ground truth.** In one category (plain writer, earlier preference judged as dropped) the reader is still
  right 83% of the time, which suggests the judge is too strict there. The sample check (Section 5.7) agrees: the judge misses some
  stated preferences, and it misses added claims that come with a reason.
''')

w('## 7 Conclusion\n')
w(f"""We asked whether LLM memory keeps the difference between what a user chose and what the user likes. On controlled conversations,
three open 8–9B models mostly fail to keep it without help. For the Qwen models a reminder or three worked examples fix this when
the full conversation is available ({g('qwen3-8b', 'j_shot', 'acc')}% for Qwen3-8B with examples); Llama-3.1-8B stays low. The weak point is the memory: a model-written note often adds a preference that was never
stated, and accuracy drops to {g('qwen3-8b', 'r_struct_shot', 'acc')}–{g('qwen3-8b', 'r_plain_shot', 'acc')}%. Fine-tuning only the memory writer raises it to
{P(T('qwen3-8b_lora', 'test', 'r_plain_shot')['acc'])}% and holds on another author's data. Future work should train the writer to keep earlier preferences
across a forced choice, test longer and less explicit conversations, and validate the labels and the judge with independent annotators.
""")

w('## 8 Division of work\n')
w("""- **Yufeng Zeng:** part of the memory experiments; the judge-model check (Section 5.7), the error analysis of the fine-tuned
  writer (Section 5.8), and the packaging of code and data for reproducibility (Section 9).
- **Hanyun Cui:** [TODO: Hanyun to fill in.]
- **Ze Dong:** [TODO: Ze to fill in.]
""")

w('## 9 Code and reproducibility\n')
w('''Code, data, raw model outputs and judge answers: https://github.com/zedoodez/cse595project.

Code is in `src/`: `build.py` and `build_train.py` build the data, `run.py` runs all judgment and memory experiments, `train.py`
trains the adapter, `audit.py` and `rec.py` run the judge model, `score.py`, `audit_score.py` and `rec_score.py` compute the tables,
`fig.py` draws the figures and `report.py` writes this file. `hcheck.py` draws the judge-check sample and `hcheck_score.py` scores
it (Section 5.7); `fail.py` lists the errors left after fine-tuning (Section 5.8). Raw model outputs and judge answers are in `runs/`;
the large `rec.jsonl` files are stored gzipped (`gunzip -k runs/*/rec.jsonl.gz`). The LoRA adapter weights (175 MB) are not in the
repository; they are only needed to write new memories, not to score or plot. All scoring, table and report scripts run on a CPU.
Model and weight paths are set with the `WEIGHTS` and `PILOT` environment variables; `README.md` gives the full commands.
Software: vLLM 0.30, PyTorch 2.13, transformers 5.17, peft 0.22.
''')

w('## References\n')
w('''- Chhikara et al. 2025. Mem0: Building production-ready AI agents with scalable long-term memory. arXiv:2504.19413.
- Feng et al. 2026. How does personalized memory shape LLM behavior? arXiv:2601.16621.
- Gardner et al. 2020. Evaluating models' local decision boundaries via contrast sets. Findings of EMNLP.
- Gururangan et al. 2018. Annotation artifacts in natural language inference data. NAACL.
- Hu et al. 2022. LoRA: Low-rank adaptation of large language models. ICLR.
- Jiang et al. 2025. PersonaMem-v2. arXiv:2512.06688.
- Kim et al. 2025. CUPID: Evaluating personalized and contextualized alignment of LLMs from interactions. COLM.
- Maharana et al. 2024. Evaluating very long-term conversational memory of LLM agents (LoCoMo). ACL.
- Maynez et al. 2020. On faithfulness and factuality in abstractive summarization. ACL.
- Packer et al. 2023. MemGPT: Towards LLMs as operating systems. arXiv:2310.08560.
- Park et al. 2023. Generative agents: Interactive simulacra of human behavior. UIST.
- Poliak et al. 2018. Hypothesis only baselines in natural language inference. *SEM.
- Wang et al. 2023. Self-consistency improves chain of thought reasoning in language models. ICLR.
- Wang et al. 2026. FinPerMA. arXiv:2608.04095.
- Wilf et al. 2024. Think twice: Perspective-taking improves large language models' theory-of-mind capabilities. ACL.
- Wu et al. 2025. LongMemEval: Benchmarking chat assistants on long-term interactive memory. ICLR.
- Xu et al. 2025. A-Mem: Agentic memory for LLM agents. arXiv:2502.12110.
- Yang et al. 2025. Qwen3 technical report. arXiv:2505.09388.
- Yoon et al. 2026. BenchPreS. EMNLP.
- Zhao et al. 2025. Do LLMs recognize your preferences? Evaluating personalized preference following in LLMs. ICLR.
- Zhong et al. 2024. MemoryBank: Enhancing large language models with long-term memory. AAAI.
''')
w('## Appendix A: Changes from the proposal and response to reviews\n')
w(f'''| Point raised | What we did |
|---|---|
| Label validation, inter-annotator agreement; how two annotators review the data and a third resolves disagreements | {AG} |
| Trivial baselines | Added: always the chosen option (60.0%), always UNKNOWN (20.0%). |
| Is the reminder effect just prompt length? | Added a length-matched neutral text. It does not help. |
| Table 1: "Combined" row and short column names | Tables now spell out each setting and use explicit condition names. |
| Prioritize RQ1 and RQ2; choose LoRA or DPO | RQ1 and RQ2 are complete on three models. For RQ3 we ran LoRA only. |
| Dataset size and splits | 150 test, 480 train, separate families; see Section 3. |
| Definition of UNKNOWN | Stated in Section 3 and in every prompt. |
| What is taken from PrefEval | Only preference dimensions for the pilot set; see Section 3. |
| A non-Qwen model | Added Llama-3.1-8B. |
| Longer conversations, distractors | Added the test + distractors set. |
| Word-limit ablation | 40, 80 and 160 words; see Section 5.2. |
| Per-class precision and recall | Section 5.1. |
| Memory errors conditional on a correct full-conversation answer | "Lost / correct" column in Sections 5.2 and 5.4. |
| Which model generated the data | Section 3. |
| Compute | One A40 GPU (48 GB), about 17 GPU hours in total including failed runs. |
| Recommendation rubric | Judge-model questions in Section 5.5 instead of full human annotation; the judge is checked on a 120-item sample in Section 5.7. |
| Error analysis | Judge audit of every memory (Section 5.3), plus a hand reading of every error left after fine-tuning (Section 5.8). |
| Missing citations | Added Generative Agents, MemGPT, MemoryBank, A-Mem, LoCoMo, Maynez et al. (2020), contrast sets, Poliak et al. (2018). |
''')

X = '\n'.join(O) + '\n'
for k, v in SUB.items():
    X = X.replace(k, v)
open(R + 'report.md', 'w', encoding='utf-8', newline='\n').write(X)
print('written', sum(len(x.split()) for x in O), 'words')
