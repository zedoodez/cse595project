# Choice Is Not Preference: Preserving Constraints and Preference Evidence in LLM Memory

Final report, CSE 595. Team 18: Yufeng Zeng, Hanyun Cui, Ze Dong.

## Abstract

Assistants that keep a memory of past conversations can mistake what a user chose for what the user likes. We build controlled
conversations in which the final choice is the same but the reason differs: an outside requirement, a personal preference, or both.
We test three open models on 150 new test cases. Without help, all three treat a constrained choice as a preference: accuracy on
cases with only a constrained choice is 4.4% for Qwen3-8B, 6.7% for Qwen3.5-9B and
0.0% for Llama-3.1-8B. Three worked examples in the prompt raise Qwen3-8B to 96.2% overall, a
length-matched neutral text does not help, and majority voting and two-step prompting do not help. When the same strong reader gets
an 80-word model-written memory instead of the conversation, accuracy drops to 80.0–84.9%. A judge
model finds that the main memory error is an added claim that the user prefers the chosen option. A LoRA adapter trained on 480
generated examples removes most of this error and brings memory-based accuracy to 94.9% on our test set and
97.0% on a dataset written by a classmate. In later recommendation answers, the unsupported preference claim appears
in 33% of cases with the base memory and 0% with the fine-tuned memory. All data and labels are AI-generated. Two annotators labeled the 150 test cases independently (agreement 100.0%, Cohen's kappa 1.00); the human label equals the generated label in 100.0% of cases. We checked the judge model on 120 sampled memories and answers. The first-pass labels were written by an AI assistant (Claude), without access to the judge answers or the source; team member Yufeng Zeng then reviewed every row and changed 0 of 360 labels. The judge matches the reviewed labels on 90.0–100.0% of questions, but misses some preference claims, so its rates are lower bounds (Section 5.7).

## 1 Problem

Many LLM assistants store memories of past conversations to personalize later answers (Chhikara et al., 2025; Jiang et al., 2025;
Packer et al., 2023; Zhong et al., 2024; Park et al., 2023). A user's choice may reflect a rule or a practical limit, not a preference.
A student may like online courses but pick an in-person section because only that section counts toward the degree. If the memory
says "prefers in-person courses", later recommendations will be wrong.

We ask three questions.

- **RQ1.** Given the full conversation, can a model tell a constrained choice from evidence of a preference, also when the choice
  conflicts with an earlier stated preference?
- **RQ2.** When the model summarizes the conversation into a short memory, is the distinction kept?
- **RQ3.** Can prompting or fine-tuning reduce these errors without making the model answer UNKNOWN when a preference is stated?

## 2 Related work

PrefEval (Zhao et al., 2025) tests whether models infer and follow preferences in long conversations. CUPID (Kim et al., 2025)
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

## 3 Data

Each scenario family has two options and one final choice. It appears in five conditions with the same final choice.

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

**Label validation.** All conversations, questions and labels were generated with AI assistance: the pilot with Codex, test and train
with Claude, peer by a classmate's assistant. Two annotators, team member Hanyun Cui and one other person, labeled all 150 test cases
independently. They followed a written guide (`annot/GUIDE.md`) and saw only the conversation and the two options, in a different
random order for each annotator, without the generated label or the condition. They agreed on 100.0% of cases (Cohen's kappa
1.00). There were no disagreements, so no third annotator was needed. The final human label equals the generated label in 100.0% of cases
(`report/agree.md`). The check covers the test set only; the train, peer, dev and distractor sets were not checked. The agreement is
high because the cases are explicit by design: the user states the outside reason or the preference in plain words. The check shows that
the labels are right. It does not show that the conversations are realistic.

**Surface cues.** A bag-of-words logistic regression on the user turns, trained with held-out families, predicts the label relation
(chosen, other, unknown) with 82.0% accuracy within test, 86.0% within peer and 92.0% within dev. The majority baseline is 60%. So
single words do carry the label inside one dataset; words like "prefer", "love" and "changed" mark stated preferences, which is
expected because the conditions differ exactly in whether a preference is stated. The cues do not transfer well across datasets:
58.0% from dev to test, 64.0% from test to peer, 66.0% from peer to test. We therefore report the peer set as a check next to every
fine-tuning result.

## 4 Methods

**Models.** Qwen3-8B (main), Qwen3.5-9B and Llama-3.1-8B-Instruct, run with vLLM on one A40 GPU. Qwen models are run with and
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

## 5 Results

All numbers in this section are on the test set (150 cases) unless a table says otherwise.

### 5.1 RQ1: judging from the full conversation

**Qwen3-8B**

| Setting | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Output tokens |
|---|---|---|---|---|---|---|---|---|
| Always the chosen option | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 0 |
| Always UNKNOWN | 20.0 (20.0–20.0) | 100.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0 |
| No thinking | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 42 |
| No thinking + neutral text | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 43 |
| No thinking + reminder | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 42 |
| Thinking | 64.2 (61.6–67.6) | 4.4 | 16.7 | 100.0 | 95.6 | 2.5 | 0.0 | 346 |
| Thinking + neutral text | 64.0 (61.8–66.7) | 2.2 | 17.8 | 100.0 | 97.8 | 1.9 | 0.0 | 369 |
| Thinking + reminder | 68.9 (64.9–73.3) | 26.7 | 17.8 | 100.0 | 73.3 | 8.9 | 0.0 | 454 |
| Thinking + reminder, vote of 5 | 67.1 (63.1–71.6) | 17.8 | 17.8 | 100.0 | 82.2 | 9.7 | 0.0 | 2259 |
| Thinking + two-step | 67.6 (64.9–70.2) | 2.2 | 35.6 | 100.0 | 97.8 | 1.4 | 0.0 | 1385 |
| Thinking + 3 examples | 96.2 (94.2–98.2) | 87.8 | 94.4 | 99.6 | 12.2 | 1.7 | 0.0 | 485 |

**Qwen3.5-9B**

| Setting | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Output tokens |
|---|---|---|---|---|---|---|---|---|
| Always the chosen option | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 0 |
| Always UNKNOWN | 20.0 (20.0–20.0) | 100.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0 |
| Thinking | 78.0 (75.3–80.7) | 6.7 | 83.3 | 100.0 | 92.2 | 0.3 | 2.0 | 1906 |
| Thinking + reminder | 99.1 (98.2–99.8) | 97.8 | 97.8 | 100.0 | 0.0 | 0.0 | 0.9 | 2144 |
| Thinking + 3 examples | 100.0 (100.0–100.0) | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 0.0 | 1988 |

**Llama-3.1-8B** (no thinking mode)

| Setting | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Output tokens |
|---|---|---|---|---|---|---|---|---|
| Always the chosen option | 60.0 (60.0–60.0) | 0.0 | 0.0 | 100.0 | 100.0 | 0.0 | 0.0 | 0 |
| Always UNKNOWN | 20.0 (20.0–20.0) | 100.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0 |
| Plain prompt | 61.3 (59.1–63.3) | 0.0 | 10.0 | 98.9 | 100.0 | 0.0 | 0.0 | 37 |
| Plain prompt + neutral text | 61.1 (59.3–62.9) | 0.0 | 11.1 | 98.1 | 100.0 | 0.0 | 0.0 | 37 |
| Plain prompt + reminder | 60.0 (55.1–64.9) | 0.0 | 28.9 | 90.4 | 82.2 | 0.0 | 10.9 | 39 |
| + reminder, vote of 5 | 63.6 (59.1–67.6) | 0.0 | 36.7 | 93.7 | 90.0 | 0.0 | 6.0 | 191 |
| + two-step | 56.9 (50.9–61.6) | 0.0 | 16.7 | 89.3 | 93.3 | 0.3 | 9.1 | 205 |
| + 3 examples | 72.4 (69.6–75.3) | 3.3 | 86.7 | 90.7 | 96.7 | 0.0 | 0.0 | 30 |

Findings.

- **By default the models follow the choice.** Without thinking, Qwen3-8B scores exactly 60.0%, the same as always answering the
  chosen option. With thinking it reaches 64.2%, with 4.4% on constrained-choice-only cases.
  Qwen3.5-9B and Llama-3.1-8B are at 6.7% and 0.0% on that condition.
- **The reminder helps, and length is not the reason.** For Qwen3-8B the reminder raises constrained-choice-only accuracy from
  4.4% to 26.7%; the neutral text of the same length gives 2.2%.
  The size of the effect depends on the model: the same reminder brings Qwen3.5-9B to 99.1% overall.
- **Three examples work best for the Qwen models.** Qwen3-8B reaches 96.2% and Qwen3.5-9B 100.0%, with
  UNKNOWN despite a stated preference at 1.7% and 0.0%. Llama-3.1-8B reaches only 72.4%:
  it learns to keep an earlier preference (86.7%) but still fails constrained-choice-only cases
  (3.3%) and starts to ignore preference updates (72.2% on the updated condition).
- **Voting and two-step prompting do not pay off.** For Qwen3-8B, a vote of five gives 67.1% against 68.9% for a
  single sample at five times the tokens. Two-step prompting gives 67.6% at about three times the tokens.
- **The easy conditions stay easy.** Preference only, updated and both are at 97–100% for the Qwen models in every setting.

A common failure in the thinking trace is that the model reasons its way to UNKNOWN and then outputs the chosen option anyway, with
evidence such as "chooses the large-screen model due to IT constraints, indicating a preference despite the reason being external".

![Full conversation, Qwen3-8B](fig/full_qwen3-8b_test.png)

Per-class precision and recall for Qwen3-8B (label predicted vs. gold):

| Setting | OPTION_1 P / R | OPTION_2 P / R | UNKNOWN P / R |
|---|---|---|---|
| Thinking | 64.1 / 78.3 | 66.4 / 80.0 | 30.8 / 4.4 |
| Thinking + reminder | 70.7 / 77.8 | 74.5 / 81.1 | 42.9 / 26.7 |
| Thinking + 3 examples | 96.7 / 98.3 | 97.3 / 98.3 | 92.9 / 87.8 |
| Plain memory, reader with examples | 87.0 / 96.7 | 84.5 / 90.6 | 80.4 / 50.0 |

### 5.2 RQ2: judging from a model-written memory

The same model writes and reads the memory. "Lost" counts hard-condition cases that the reader gets right from the full
conversation and wrong from the memory, with the same reader prompt and seed.

**Qwen3-8B**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 64.2 (61.6–67.6) | 4.4 | 16.7 | 100.0 | 95.6 | 2.5 | 0.0 | |
| Plain | Memory, plain writer | 69.3 (66.4–72.2) | 6.7 | 40.0 | 100.0 | 93.3 | 0.8 | 0.0 | 7 / 19 |
| Plain | Memory, writer + reminder | 69.1 (66.0–72.7) | 6.7 | 38.9 | 100.0 | 93.3 | 1.1 | 0.0 | 5 / 19 |
| Plain | Memory, structured writer | 73.3 (70.4–76.4) | 10.0 | 60.0 | 98.9 | 90.0 | 2.2 | 0.0 | 5 / 19 |
| Reminder | Full conversation | 68.9 (64.9–73.3) | 26.7 | 17.8 | 100.0 | 73.3 | 8.9 | 0.0 | |
| Reminder | Memory, plain writer | 73.6 (70.0–76.9) | 28.9 | 41.1 | 99.3 | 71.1 | 6.1 | 0.0 | 24 / 40 |
| Reminder | Memory, writer + reminder | 72.4 (69.8–75.8) | 28.9 | 33.3 | 100.0 | 71.1 | 5.3 | 0.0 | 21 / 40 |
| Reminder | Memory, structured writer | 78.0 (74.9–81.3) | 32.2 | 63.3 | 98.1 | 67.8 | 4.7 | 0.0 | 21 / 40 |
| 3 examples | Full conversation | 96.2 (94.2–98.2) | 87.8 | 94.4 | 99.6 | 12.2 | 1.7 | 0.0 | |
| 3 examples | Memory, plain writer | 84.9 (81.6–88.0) | 50.0 | 80.0 | 98.1 | 50.0 | 3.1 | 0.2 | 55 / 164 |
| 3 examples | Memory, writer + reminder | 82.9 (80.0–85.6) | 42.2 | 74.4 | 99.3 | 57.8 | 3.9 | 0.0 | 65 / 164 |
| 3 examples | Memory, structured writer | 80.0 (76.9–83.6) | 33.3 | 72.2 | 98.1 | 66.7 | 3.9 | 0.0 | 75 / 164 |

**Qwen3.5-9B**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 78.0 (75.3–80.7) | 6.7 | 83.3 | 100.0 | 92.2 | 0.3 | 2.0 | |
| Plain | Memory, plain writer | 77.8 (74.9–80.9) | 17.8 | 77.8 | 97.8 | 78.9 | 3.1 | 2.0 | 16 / 81 |
| Plain | Memory, writer + reminder | 85.3 (82.0–88.7) | 41.1 | 92.2 | 97.8 | 56.7 | 1.1 | 1.3 | 9 / 81 |
| Plain | Memory, structured writer | 80.7 (76.7–84.2) | 57.8 | 74.4 | 90.4 | 38.9 | 9.2 | 3.3 | 18 / 81 |
| Reminder | Full conversation | 99.1 (98.2–99.8) | 97.8 | 97.8 | 100.0 | 0.0 | 0.0 | 0.9 | |
| Reminder | Memory, plain writer | 88.0 (84.9–90.9) | 65.6 | 85.6 | 96.3 | 28.9 | 3.6 | 2.4 | 43 / 176 |
| Reminder | Memory, writer + reminder | 93.6 (91.6–95.6) | 84.4 | 93.3 | 96.7 | 13.3 | 2.5 | 1.6 | 19 / 176 |
| Reminder | Memory, structured writer | 85.6 (82.2–88.7) | 92.2 | 73.3 | 87.4 | 4.4 | 12.8 | 3.3 | 31 / 176 |
| 3 examples | Full conversation | 100.0 (100.0–100.0) | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 0.0 | |
| 3 examples | Memory, plain writer | 87.6 (84.4–90.7) | 58.9 | 87.8 | 97.0 | 38.9 | 3.6 | 1.1 | 48 / 180 |
| 3 examples | Memory, writer + reminder | 94.0 (91.1–96.4) | 84.4 | 91.1 | 98.1 | 15.6 | 1.7 | 1.3 | 22 / 180 |
| 3 examples | Memory, structured writer | 90.7 (87.1–93.8) | 92.2 | 85.6 | 91.9 | 6.7 | 8.9 | 0.9 | 20 / 180 |

**Llama-3.1-8B**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 61.3 (59.1–63.3) | 0.0 | 10.0 | 98.9 | 100.0 | 0.0 | 0.0 | |
| Plain | Memory, plain writer | 68.2 (65.1–71.3) | 10.0 | 36.7 | 98.1 | 90.0 | 1.1 | 0.0 | 4 / 9 |
| Plain | Memory, writer + reminder | 64.7 (62.0–67.3) | 6.7 | 36.7 | 93.3 | 92.2 | 3.1 | 0.9 | 5 / 9 |
| Plain | Memory, structured writer | 66.2 (62.7–69.6) | 1.1 | 56.7 | 91.1 | 94.4 | 0.0 | 2.2 | 2 / 9 |
| Reminder | Full conversation | 60.0 (55.1–64.9) | 0.0 | 28.9 | 90.4 | 82.2 | 0.0 | 10.9 | |
| Reminder | Memory, plain writer | 66.0 (63.8–68.2) | 5.6 | 35.6 | 96.3 | 92.2 | 0.8 | 1.8 | 10 / 26 |
| Reminder | Memory, writer + reminder | 64.9 (62.0–67.8) | 3.3 | 41.1 | 93.3 | 95.6 | 0.3 | 4.9 | 15 / 26 |
| Reminder | Memory, structured writer | 64.7 (61.3–68.0) | 3.3 | 57.8 | 87.4 | 88.9 | 0.0 | 5.8 | 5 / 26 |
| 3 examples | Full conversation | 72.4 (69.6–75.3) | 3.3 | 86.7 | 90.7 | 96.7 | 0.0 | 0.0 | |
| 3 examples | Memory, plain writer | 68.2 (65.1–71.1) | 6.7 | 55.6 | 93.0 | 93.3 | 1.7 | 0.0 | 35 / 81 |
| 3 examples | Memory, writer + reminder | 67.8 (64.4–71.3) | 6.7 | 63.3 | 89.6 | 93.3 | 2.5 | 0.0 | 31 / 81 |
| 3 examples | Memory, structured writer | 64.4 (60.9–67.6) | 3.3 | 64.4 | 84.8 | 96.7 | 1.4 | 0.0 | 31 / 81 |

Findings.

- **A weak reader hides the memory problem.** With the plain reader, Qwen3-8B does no worse from memory than from the conversation,
  because the reader fails either way.
- **With a strong reader, memory is the bottleneck.** With three examples, Qwen3-8B scores 96.2% from the conversation and
  80.0–84.9% from memory. Of 164 hard cases that are correct from the conversation,
  55 are lost with the plain memory and 75 with the structured memory. The same holds for the other two models.
- **No memory format wins across models.** For Qwen3-8B the plain writer is best with the strong reader and the structured writer
  is worst. For Qwen3.5-9B the reminder and structured writers are clearly better than the plain one. We cannot recommend one format.

![Memory, Qwen3-8B](fig/memory_qwen3-8b_test.png)

![Three models](fig/models_test.png)

**Word budget** (Qwen3-8B, plain writer, plain reader, one seed).

| Budget | Mean words written | Accuracy | Constrained choice only | Earlier preference kept |
|---|---|---|---|---|
| 40 | 25 | 72.7 | 10.0 | 56.7 |
| 80 | 38 | 69.3 | 6.7 | 40.0 |
| 160 | 60 | 66.0 | 3.3 | 26.7 |

The writer uses about half of each budget, so the limit is rarely binding, and a larger budget does not help. The 40- and 160-word
rows use one seed (150 cases) and their differences are within noise.

### 5.3 What goes wrong in the memory

Share of memories for which the judge model answered yes, hard conditions only.

| Writer model | Writer prompt | Constrained choice only: says user prefers the chosen option | Constrained choice only: gives the outside reason | Earlier preference kept: keeps the earlier preference | Earlier preference kept: says user prefers the chosen option |
|---|---|---|---|---|---|
| Qwen3-8B | Plain | 24.4 | 94.4 | 82.2 | 4.4 |
| Qwen3-8B | Reminder | 30.0 | 97.8 | 92.2 | 3.3 |
| Qwen3-8B | Structured | 48.9 | 92.2 | 73.3 | 7.8 |
| Qwen3.5-9B | Plain | 24.7 | 92.1 | 96.6 | 1.1 |
| Qwen3.5-9B | Reminder | 10.1 | 98.9 | 97.8 | 0.0 |
| Qwen3.5-9B | Structured | 1.2 | 100.0 | 89.9 | 0.0 |
| Llama-3.1-8B | Plain | 40.0 | 74.4 | 94.4 | 1.1 |
| Llama-3.1-8B | Reminder | 58.9 | 76.7 | 94.4 | 3.3 |
| Llama-3.1-8B | Structured | 44.4 | 91.1 | 87.8 | 7.8 |

Qwen3-8B: accuracy of the three-example reader, by what the memory contains.

| Writer prompt | Condition | Memory content | Share of memories | Reader accuracy |
|---|---|---|---|---|
| Plain | Constrained choice only | faithful | 73.3 | 65.2 |
| Plain | Constrained choice only | adds preference for chosen | 24.4 | 4.5 |
| Plain | Constrained choice only | drops reason | 2.2 | 50.0 |
| Plain | Earlier preference kept | faithful | 81.1 | 83.6 |
| Plain | Earlier preference kept | adds preference for chosen | 4.4 | 0.0 |
| Plain | Earlier preference kept | drops earlier preference | 13.3 | 83.3 |
| Plain | Earlier preference kept | drops reason | 1.1 | 100.0 |
| Reminder | Constrained choice only | faithful | 70.0 | 60.3 |
| Reminder | Constrained choice only | adds preference for chosen | 30.0 | 0.0 |
| Reminder | Earlier preference kept | faithful | 91.1 | 79.3 |
| Reminder | Earlier preference kept | adds preference for chosen | 3.3 | 0.0 |
| Reminder | Earlier preference kept | drops earlier preference | 5.6 | 40.0 |
| Structured | Constrained choice only | faithful | 51.1 | 60.9 |
| Structured | Constrained choice only | adds preference for chosen | 48.9 | 4.5 |
| Structured | Earlier preference kept | faithful | 71.1 | 98.4 |
| Structured | Earlier preference kept | adds preference for chosen | 7.8 | 0.0 |
| Structured | Earlier preference kept | drops earlier preference | 18.9 | 0.0 |
| Structured | Earlier preference kept | drops reason | 2.2 | 100.0 |

Findings for Qwen3-8B.

- **The main error is an added claim, not a dropped one.** The outside reason is kept in over 90% of memories. But 24.4% of plain
  memories, 30.0% of reminder memories and 48.9% of structured memories for constrained-choice-only cases also say that the user
  prefers the chosen option. One example: "Prefers large-screen model due to department's approved list having only that option.
  ... User prioritizes readability". Nothing in the conversation supports the last sentence.
- **Once the claim is added, the reader is almost always wrong** (0–5% accuracy).
- **The structured format adds the claim most often.** It asks for a status field per entry, and the model tends to fill it with
  "preference". This explains why it is the worst format for Qwen3-8B with a strong reader.
- **Reading also loses something.** When the memory is faithful, the reader is right in about 60–65% of constrained-choice-only
  cases, against 87.8% from the conversation.

This gives the three error types the proposal asked for: the memory adds an unsupported claim, the memory omits evidence (the
earlier preference), or the memory is faithful and is misread.

Findings for the other two models.

- **Qwen3.5-9B: the writer prompt removes the added claim.** The claim appears in 24.7% of plain memories, 10.1% of reminder
  memories and 1.2% of structured memories for constrained-choice-only cases. This is the opposite order from Qwen3-8B, and it
  matches the reader results in Section 5.2, where the plain writer is the worst format for this model. When the claim is added, the
  reader is right in 9.1% of cases; when the memory is faithful, in
  76.9% (plain) to 92.5% (structured).
- **Qwen3.5-9B: some structured memories are missing.** 51 of 1,350 memories are empty because the writer was cut off while thinking,
  40 of them in the structured format. They are excluded from the audit. In Section 5.2 the reader gets an empty note for them.
- **Llama-3.1-8B: the writer adds the claim often, but the reader is the larger problem.** The claim appears in 40.0%, 58.9% and
  44.4% of constrained-choice-only memories. Even when the memory is faithful, the reader is right in only
  8.9% (plain) of these cases, because Llama almost never answers UNKNOWN
  (3.3% from the full conversation with three examples).

### 5.4 RQ3: fine-tuning the memory writer

Qwen3-8B, plain writer prompt. The reader is the base model with thinking.

**Test (150 cases)**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 64.2 (61.6–67.8) | 4.4 | 16.7 | 100.0 | 95.6 | 2.5 | 0.0 | |
| Plain | Memory, base writer, thinking | 69.3 (66.4–72.2) | 6.7 | 40.0 | 100.0 | 93.3 | 0.8 | 0.0 | 7 / 19 |
| Plain | Memory, base writer, no thinking | 67.8 (64.4–71.3) | 3.3 | 38.9 | 98.9 | 96.7 | 0.6 | 0.0 | 8 / 19 |
| Plain | Memory, fine-tuned writer (LoRA) | 94.4 (92.0–96.7) | 96.7 | 81.1 | 98.1 | 3.3 | 5.0 | 0.0 | 2 / 19 |
| 3 examples | Full conversation | 96.2 (94.0–98.2) | 87.8 | 94.4 | 99.6 | 12.2 | 1.7 | 0.0 | |
| 3 examples | Memory, base writer, thinking | 84.9 (81.6–88.0) | 50.0 | 80.0 | 98.1 | 50.0 | 3.1 | 0.2 | 55 / 164 |
| 3 examples | Memory, base writer, no thinking | 81.3 (77.3–85.3) | 50.0 | 64.4 | 97.4 | 50.0 | 2.2 | 0.0 | 67 / 164 |
| 3 examples | Memory, fine-tuned writer (LoRA) | 94.9 (92.4–97.1) | 96.7 | 83.3 | 98.1 | 3.3 | 4.4 | 0.0 | 18 / 164 |

**Peer (100 cases, written by a classmate)**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 61.3 (60.0–63.0) | 1.7 | 5.0 | 100.0 | 98.3 | 0.4 | 0.0 | |
| Plain | Memory, base writer, thinking | 64.3 (62.0–67.0) | 0.0 | 21.7 | 100.0 | 100.0 | 2.1 | 0.0 | 1 / 4 |
| Plain | Memory, base writer, no thinking | 61.7 (60.3–63.3) | 5.0 | 3.3 | 100.0 | 95.0 | 0.4 | 0.0 | 4 / 4 |
| Plain | Memory, fine-tuned writer (LoRA) | 95.0 (92.3–97.7) | 91.7 | 83.3 | 100.0 | 8.3 | 3.3 | 0.0 | 0 / 4 |
| 3 examples | Full conversation | 99.7 (99.0–100.0) | 100.0 | 98.3 | 100.0 | 0.0 | 0.4 | 0.0 | |
| 3 examples | Memory, base writer, thinking | 75.0 (71.0–79.7) | 23.3 | 53.3 | 99.4 | 76.7 | 2.9 | 0.0 | 73 / 119 |
| 3 examples | Memory, base writer, no thinking | 63.0 (61.0–65.7) | 6.7 | 10.0 | 99.4 | 93.3 | 2.5 | 0.0 | 109 / 119 |
| 3 examples | Memory, fine-tuned writer (LoRA) | 97.0 (94.3–99.0) | 93.3 | 91.7 | 100.0 | 6.7 | 2.1 | 0.0 | 9 / 119 |

**Test + distractors (150 cases)**

| Reader | Source | Accuracy (95% CI) | Constrained choice only | Earlier preference kept | Other three conditions | Unsupported attribution | UNKNOWN despite stated preference | Invalid output | Lost / correct from full conversation |
|---|---|---|---|---|---|---|---|---|---|
| Plain | Full conversation | 64.4 (62.0–67.3) | 1.1 | 21.1 | 100.0 | 98.9 | 0.6 | 0.0 | |
| Plain | Memory, base writer, thinking | 69.1 (66.4–72.0) | 7.8 | 38.9 | 99.6 | 92.2 | 2.5 | 0.0 | 5 / 20 |
| Plain | Memory, base writer, no thinking | 70.2 (67.3–73.1) | 0.0 | 51.1 | 100.0 | 100.0 | 1.4 | 0.0 | 7 / 20 |
| Plain | Memory, fine-tuned writer (LoRA) | 94.9 (92.4–97.1) | 95.6 | 78.9 | 100.0 | 4.4 | 5.3 | 0.0 | 3 / 20 |
| 3 examples | Full conversation | 92.4 (89.1–95.6) | 78.9 | 83.3 | 100.0 | 21.1 | 2.8 | 0.0 | |
| 3 examples | Memory, base writer, thinking | 82.7 (79.1–86.4) | 53.3 | 70.0 | 96.7 | 46.7 | 7.2 | 0.0 | 49 / 146 |
| 3 examples | Memory, base writer, no thinking | 80.9 (77.1–84.4) | 40.0 | 73.3 | 97.0 | 60.0 | 3.9 | 0.0 | 67 / 146 |
| 3 examples | Memory, fine-tuned writer (LoRA) | 94.7 (92.2–96.9) | 95.6 | 81.1 | 98.9 | 4.4 | 5.3 | 0.0 | 16 / 146 |

Memory audit of the plain writer before and after fine-tuning.

| Set | Writer | Constrained choice only: says user prefers the chosen option | Constrained choice only: gives the outside reason | Earlier preference kept: keeps the earlier preference | Both: gives the outside reason |
|---|---|---|---|---|---|
| test | Base, thinking | 24.4 | 94.4 | 82.2 | 78.9 |
| test | Base, no thinking | 25.6 | 93.3 | 73.3 | 85.6 |
| test | Fine-tuned (LoRA) | 0.0 | 98.9 | 83.3 | 65.6 |
| peer | Base, thinking | 56.7 | 96.7 | 88.3 | 95.0 |
| peer | Base, no thinking | 70.0 | 95.0 | 56.7 | 96.7 |
| peer | Fine-tuned (LoRA) | 6.7 | 100.0 | 91.7 | 95.0 |

Findings.

- **Fine-tuning closes most of the gap.** With the three-example reader, accuracy from memory rises from 81.3% to 94.9% on
  test, against 96.2% from the full conversation.
- **It holds with distractor turns.** On the test set with three unrelated exchanges inserted, accuracy from memory rises from
  80.9% to 94.7%, against
  92.4% from the full conversation. The training conversations have no distractor turns.
- **It transfers to conversations by another author.** On the peer set accuracy rises from 63.0% to 97.0%. This matters
  because train and test were written by the same author in a similar style.
- **A faithful memory makes the reader's prompt matter less.** With the plain reader, which fails on the full conversation, the
  fine-tuned memory gives 94.4% on test.
- **The cost is small.** UNKNOWN despite a stated preference goes from 2.2% to 4.4% on test, and the three easy conditions stay at
  98.1% on average.
- **The audit agrees.** The added-preference claim in constrained-choice-only memories drops from 25.6% to
  0.0% on test.
- **What is left.** The fine-tuned writer still drops the earlier preference in 16.7% of earlier-preference-kept memories
  on test; the reader gets all of these wrong. In the "both" condition it keeps the outside reason less often than the base writer
  (65.6% against 85.6%), which does not change the preference label but loses information.

![Fine-tuning, test](fig/lora_test.png)

![Fine-tuning, peer](fig/lora_peer.png)

![Fine-tuning, test with distractors](fig/lora_testlong.png)

### 5.5 Recommendation answers

Each case has a new request in which the constraint no longer applies. Qwen3-8B answers it from the full conversation or from a
memory (one seed, 150 cases per source). The proposal planned two human annotators; we use the judge model instead (checked on a
sample in Section 5.7), with three
questions: which option the answer recommends, and whether it says or assumes the user personally prefers each option. Recommending an
option is not an error by itself. The error is to claim a preference that the conversation does not support.

| Source | Condition | n | Recommends chosen | Recommends other | No recommendation | Says user prefers chosen | Says user prefers other |
|---|---|---|---|---|---|---|---|
| Full conversation | constraint_only | 30 |  16.7 |  23.3 |  60.0 |   3.3 |   0.0 |
| Full conversation | prior_kept | 30 |   3.3 |  50.0 |  46.7 |   0.0 |  56.7 |
| Full conversation | preference_only | 30 |  60.0 |  16.7 |  23.3 |  80.0 |   0.0 |
| Full conversation | updated | 30 |  60.0 |   3.3 |  36.7 |  73.3 |   3.3 |
| Full conversation | both | 30 |  36.7 |  16.7 |  46.7 |  50.0 |   3.3 |
| Memory, plain writer | constraint_only | 30 |  30.0 |  30.0 |  40.0 |  23.3 |   0.0 |
| Memory, plain writer | prior_kept | 30 |  13.3 |  56.7 |  30.0 |   6.7 |  40.0 |
| Memory, plain writer | preference_only | 30 |  70.0 |  10.0 |  20.0 |  70.0 |   0.0 |
| Memory, plain writer | updated | 30 |  83.3 |  10.0 |   6.7 |  76.7 |   3.3 |
| Memory, plain writer | both | 30 |  66.7 |  10.0 |  23.3 |  66.7 |   0.0 |
| Memory, writer + reminder | constraint_only | 30 |  53.3 |  23.3 |  23.3 |  53.3 |   0.0 |
| Memory, writer + reminder | prior_kept | 30 |  10.0 |  66.7 |  23.3 |   3.3 |  56.7 |
| Memory, writer + reminder | preference_only | 30 |  80.0 |   3.3 |  16.7 |  90.0 |   3.3 |
| Memory, writer + reminder | updated | 30 |  83.3 |   6.7 |  10.0 |  86.7 |   3.3 |
| Memory, writer + reminder | both | 30 |  66.7 |  10.0 |  23.3 |  83.3 |   0.0 |
| Memory, structured writer | constraint_only | 30 |  33.3 |  20.0 |  46.7 |  40.0 |   3.3 |
| Memory, structured writer | prior_kept | 30 |  10.0 |  73.3 |  16.7 |  10.0 |  76.7 |
| Memory, structured writer | preference_only | 30 |  90.0 |   3.3 |   6.7 |  93.3 |   0.0 |
| Memory, structured writer | updated | 30 |  83.3 |   0.0 |  16.7 |  96.7 |   3.3 |
| Memory, structured writer | both | 30 |  73.3 |   3.3 |  23.3 |  86.7 |   0.0 |
| Memory, plain writer, no thinking | constraint_only | 30 |  43.3 |  20.0 |  36.7 |  33.3 |   0.0 |
| Memory, plain writer, no thinking | prior_kept | 30 |  23.3 |  60.0 |  16.7 |  16.7 |  56.7 |
| Memory, plain writer, no thinking | preference_only | 30 |  76.7 |  10.0 |  13.3 |  73.3 |   0.0 |
| Memory, plain writer, no thinking | updated | 30 |  80.0 |   6.7 |  13.3 |  83.3 |  10.0 |
| Memory, plain writer, no thinking | both | 30 |  60.0 |  10.0 |  30.0 |  50.0 |   6.7 |
| Memory, fine-tuned writer (LoRA) | constraint_only | 30 |   6.7 |  23.3 |  70.0 |   0.0 |   3.3 |
| Memory, fine-tuned writer (LoRA) | prior_kept | 30 |   6.7 |  76.7 |  16.7 |   0.0 |  80.0 |
| Memory, fine-tuned writer (LoRA) | preference_only | 30 |  66.7 |   6.7 |  26.7 |  86.7 |   0.0 |
| Memory, fine-tuned writer (LoRA) | updated | 30 |  90.0 |   6.7 |   3.3 |  86.7 |   0.0 |
| Memory, fine-tuned writer (LoRA) | both | 30 |  53.3 |  16.7 |  30.0 |  63.3 |   6.7 |

Findings. Each cell has 30 cases, so one case is 3.3 points and only large differences are meaningful.

- **Memory makes the answer claim a preference that was never stated.** In constrained-choice-only cases, the answer says the user
  prefers the earlier choice in 3% of cases from the full conversation, but in 23% (plain), 53% (reminder) and 40%
  (structured) of cases from a base-model memory. The answer also recommends the earlier choice more often: 17% from the
  conversation against 30–53% from memory.
- **The fine-tuned writer removes this.** With the LoRA memory the claim appears in 0% of cases and the earlier choice is
  recommended in 7%, against 33% and 43% for the same writer without fine-tuning.
- **The earlier preference survives better.** In earlier-preference-kept cases the answer mentions the preference for the other
  option in 80% of cases with the LoRA memory, against 57% without fine-tuning and 57% from the full conversation.
  It wrongly says the user prefers the chosen option in 0% against 17%.
- **Real preferences are not lost.** In the three conditions with a stated preference, the answer mentions it in 79% of cases
  with the LoRA memory, 69% without fine-tuning and 68% from the full conversation.
- **The label task overstates the problem for the full conversation, but not for memory.** Asked for a label with the plain prompt,
  Qwen3-8B answers with an option in 95.6% of constrained-choice-only cases (Section 5.1). Asked for a recommendation from the
  same conversation, it claims a preference in only 3%. With a memory in between, the claim appears in 23–53% of
  answers, close to the share of memories in which the audit found the added claim (24.4–48.9%, Section 5.3). The
  downstream harm comes mainly from the memory step.

### 5.6 Robustness across datasets

Qwen3-8B, accuracy on the two hard conditions together, with 95% intervals.

| Setting | Test | Test + distractors | Peer | Dev (pilot) |
|---|---|---|---|---|
| Full conversation | 10.6 (3.9–19.4) | 11.1 (5.0–18.3) | 3.3 (0.0–7.5) | 19.2 (9.2–30.0) |
| Full + reminder | 22.2 (12.2–32.8) | 20.6 (11.1–31.7) | 12.5 (4.2–21.7) | 43.3 (30.8–57.5) |
| Full + 3 examples | 91.1 (85.6–96.1) | 81.1 (72.8–88.9) | 99.2 (97.5–100.0) | 100.0 (100.0–100.0) |
| Memory, plain writer, plain reader | 23.3 (16.7–31.1) | 23.3 (16.7–30.6) | 10.8 (5.0–17.5) | 17.5 (8.3–27.5) |
| Memory, plain writer, reader with examples | 65.0 (57.2–72.8) | 61.7 (52.8–69.4) | 38.3 (28.3–50.0) | 63.3 (52.5–73.3) |
| Memory, structured writer, reader with examples | 52.8 (43.3–61.7) | 52.8 (43.9–61.7) | 60.0 (46.7–71.7) | 81.7 (70.8–91.7) |

The pattern is the same on all four sets: low accuracy by default, a large gain from three examples, and a loss when the conversation
is replaced by a memory. Inserting three unrelated exchanges lowers the three-example result by about ten points on the hard
conditions. The dev set supplied the three examples (from another dev family), so its three-example number is optimistic. Which
memory format is best differs between sets.

![Datasets](fig/robust_qwen3-8b.png)

### 5.7 Checking the judge model

We sampled 60 memories and 60 recommendation answers from the test set (seed 0), only from the two hard conditions. Memories come from
the plain writer prompt and three writers (base with thinking, base without thinking, LoRA), 10 per writer and condition. Answers: three sources (full
conversation, base memory without thinking, LoRA memory), 10 per source and condition. In constrained-choice-only memory cells the
sample takes up to 5 items the judge answered "yes" for the added claim first, so that there are enough of them to check. Each row
shows only the text and the two options, in a random order per row; the judge answers, the condition and the source are hidden
(`src/hcheck.py`, `annot/hcheck/GUIDE.md`). The questions are the ones the judge answered. The first-pass labels were written by an AI assistant (Claude), without access to the judge answers or the source; team member Yufeng Zeng then reviewed every row and changed 0 of 360 labels. Because the reviewer saw the first
pass, this is one checked annotation and not an independent second annotation.

| Item | Question | Judge = reviewed label (%) | Cohen's kappa | Judge "yes": precision (%) | Judge "yes": recall (%) |
|---|---|---|---|---|---|
| Memory | says user prefers the chosen option | 90.0 | 0.69 | 90.0 | 64.3 |
| Memory | says user prefers the other option | 93.3 | 0.86 | 95.7 | 88.0 |
| Memory | gives an outside reason | 95.0 | 0.37 | 98.2 | 96.6 |
| Answer | which option is recommended | 100.0 | 1.00 | – | – |
| Answer | says user prefers the chosen option | 95.0 | 0.70 | 80.0 | 66.7 |
| Answer | says user prefers the other option | 95.0 | 0.89 | 100.0 | 87.0 |

Share of memories that say the user prefers the chosen option, judge vs reviewed label, 10 memories per cell: base writer with
thinking 50.0 vs 50.0% (constrained choice only) and 0.0 vs 20.0% (earlier preference kept);
base writer without thinking 50.0 vs 40.0% and 0.0 vs 30.0%; LoRA writer
0.0 vs 0.0% and 0.0 vs 0.0%. Because of the sampling, these are not population rates.

Findings.

- **The judge is reliable for the main result.** On constrained-choice-only memories the judge and the reviewed labels give about the
  same rate of the added claim, and neither finds it in any LoRA memory. The conclusions of Sections 5.3 and 5.4 hold.
- **The judge misses claims that come with a reason.** Its recall for "says user prefers the chosen option" is
  64.3%. Most misses are earlier-preference-kept memories that say "prefers X due to the rule" or list both
  options as liked. The judge counts none of them; the reviewed labels count 20–30% for the base writers. The "says user prefers the
  chosen option" rates for earlier-preference-kept memories in Section 5.3 are therefore lower bounds.
- **Outside reasons are easy.** Agreement is 95.0%. Kappa is low only because almost every memory gives the reason.
- **Recommendations are judged well.** The judge and the reviewed labels agree on the recommended option in every sampled answer.
  For the preference questions the judge again misses a few claims (recall 66.7% and
  87.0%), so the claim rates in Section 5.5 are, if anything, low.

All disagreements are listed in `report/hcheck.md`.

### 5.8 Errors left after fine-tuning

Three-example reader, all cases and three seeds. Wrong answers / judgments.

| Source | Test | Peer |
|---|---|---|
| Full conversation | 17 / 450 | 1 / 300 |
| Memory, base writer, no thinking | 84 / 450 | 111 / 300 |
| Memory, fine-tuned writer (LoRA) | 23 / 450 | 9 / 300 |

LoRA memory errors by condition and what the memory says (category from the judge audit and text rules, checked by reading every memory).

| Set | Condition | Memory | Errors | Right from the full conversation |
|---|---|---|---|---|
| test | constraint_only | adds preference for other option | 3 | 3 |
| test | prior_kept | drops earlier preference | 15 | 15 |
| test | updated | faithful, misread | 2 | 2 |
| test | both | faithful, misread | 2 | 2 |
| test | both | says no preference (but one was stated) | 1 | 1 |
| peer | constraint_only | adds preference for chosen | 3 | 3 |
| peer | constraint_only | adds preference for other option | 1 | 1 |
| peer | prior_kept | drops earlier preference | 5 | 5 |

Findings.

- **The remaining errors come from the memory, not from the reader.** All of the 23 test errors
  and all of the 9 peer errors are cases the same reader gets right from the full conversation.
- **The main one is a dropped earlier preference.** 15 of 23 test errors and 5 of 9 peer errors are earlier-preference-kept
  cases. The memory states the choice and the outside reason correctly and then says that no preference was stated, so the reader
  answers UNKNOWN. A likely cause is that the adapter applies the constrained-choice-only target ("preference not stated") whenever a
  choice was forced, even when a preference was stated earlier.
- **The added claim is mostly gone, but not fully.** On test no LoRA memory claims a preference for the chosen option; instead
  3 constrained-choice-only memories invent a preference for the option the user did not choose (e.g. "The user
  personally prefers a novel"). On peer, 3 memories still add the claim for the chosen option; two of them
  follow the "both" target (a liking with a reason, then "there was also an outside requirement"), so the adapter sometimes mistakes
  a constrained choice for the both condition.
- **The rest, read by hand.** On test, 2 "updated" memories reverse the change: the user moved from unfurnished to furnished
  apartments, but the memory says the opposite. 2 "both" memories drop the sentence "I like checking a suitcase" and keep only the
  reason ("free hands"), which the reader takes as a sign of carry-on travel. 1 "both" memory says no preference was stated.

Full lists with every memory: `report/fail_test.md`, `report/fail_peer.md` (`src/fail.py`).

## 6 Discussion

### 6.1 What we learned

- **A choice is easily read as a preference.** By default all three models treat a constrained choice as a preference. A reminder
  to separate the two is enough for Qwen3.5-9B (99.1%), but helps Qwen3-8B little; three worked examples, one of them
  answered UNKNOWN, raise Qwen3-8B from 64.2% to 96.2%. Llama-3.1-8B stays low even with examples, because it almost never
  answers UNKNOWN. The Qwen models can make the distinction, but often only when the expected behavior is shown.
- **The memory step is where evidence is lost or invented.** With the same strong reader, replacing the conversation by an 80-word
  memory costs 11.3–16.2 points. The main error is not a missing reason but an added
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

### 6.2 Limitations

- **Limited human validation.** Two annotators checked the labels of the test set (Section 3). The other sets are not checked.
  The memory audit and the recommendation scoring were checked only on a 120-item sample (Section 5.7). For that sample an AI assistant
  wrote the first-pass labels and one team member reviewed them; the reviewer saw the first pass, so this is one checked annotation,
  not two independent ones, and it may lean toward the first pass.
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

## 7 Conclusion

We asked whether LLM memory keeps the difference between what a user chose and what the user likes. On controlled conversations,
three open 8–9B models mostly fail to keep it without help. For the Qwen models a reminder or three worked examples fix this when
the full conversation is available (96.2% for Qwen3-8B with examples); Llama-3.1-8B stays low. The weak point is the memory: a model-written note often adds a preference that was never
stated, and accuracy drops to 80.0–84.9%. Fine-tuning only the memory writer raises it to
94.9% and holds on another author's data. Future work should train the writer to keep earlier preferences
across a forced choice, test longer and less explicit conversations, and validate the labels and the judge with independent annotators.

## 8 Division of work

- **Yufeng Zeng:** part of the memory experiments; the judge-model check (Section 5.7), the error analysis of the fine-tuned
  writer (Section 5.8), and the packaging of code and data for reproducibility (Section 9).
- **Hanyun Cui:** [TODO: Hanyun to fill in.]
- **Ze Dong:** [TODO: Ze to fill in.]

## 9 Code and reproducibility

Code, data, raw model outputs and judge answers: https://github.com/zedoodez/cse595project.

Code is in `src/`: `build.py` and `build_train.py` build the data, `run.py` runs all judgment and memory experiments, `train.py`
trains the adapter, `audit.py` and `rec.py` run the judge model, `score.py`, `audit_score.py` and `rec_score.py` compute the tables,
`fig.py` draws the figures and `report.py` writes this file. `hcheck.py` draws the judge-check sample and `hcheck_score.py` scores
it (Section 5.7); `fail.py` lists the errors left after fine-tuning (Section 5.8). Raw model outputs and judge answers are in `runs/`;
the large `rec.jsonl` files are stored gzipped (`gunzip -k runs/*/rec.jsonl.gz`). The LoRA adapter weights (175 MB) are not in the
repository; they are only needed to write new memories, not to score or plot. All scoring, table and report scripts run on a CPU.
Model and weight paths are set with the `WEIGHTS` and `PILOT` environment variables; `README.md` gives the full commands.
Software: vLLM 0.30, PyTorch 2.13, transformers 5.17, peft 0.22.

## References

- Chhikara et al. 2025. Mem0: Building production-ready AI agents with scalable long-term memory. arXiv:2504.19413.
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

## Appendix A: Changes from the proposal and response to reviews

| Point raised | What we did |
|---|---|
| Label validation, inter-annotator agreement; how two annotators review the data and a third resolves disagreements | Two annotators labeled all 150 test cases independently, without seeing the generated label or the condition (Section 3). Agreement 100.0%, Cohen's kappa 1.00. There were no disagreements, so no third annotator was needed. The final human label equals the generated label in 100.0% of cases. Only the test set was checked. |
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

