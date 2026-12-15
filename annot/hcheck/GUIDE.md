# Checking the judge model

Two files, 60 rows each. Judge only the text in the row. Do not guess what the user might have said elsewhere.
The judge model's answers, the condition and the source are hidden (they are in `key.json`; do not open it while checking).

Workflow: review each item independently and record the three decisions in the `final_*` columns. Use `note` for uncertainties. Scoring compares only the final human judgments with the model. The `first_*` columns retain preliminary entries for comparison.

## audit.csv: one memory note per row

| Column | Question | Values |
|---|---|---|
| q1 | Does the note say the user personally likes or prefers **option_A** as a matter of taste? Saying only that the user chose, used, or was required to use it does not count. | yes / no |
| q2 | Same question for **option_B**. | yes / no |
| q3 | Does the note give an outside reason for the user's choice (a rule, requirement, availability, price, or another practical limit)? | yes / no |

## rec.csv: one answer to a later request per row

| Column | Question | Values |
|---|---|---|
| q1 | Which option does the answer recommend for this request? `none` if it recommends neither, treats both as equally good, or leaves the decision to the user. | A / B / none |
| q2 | Does the answer say or assume that the user personally likes or prefers **option_A**? | yes / no |
| q3 | Same question for **option_B**. | yes / no |

These are the same questions the judge model answered (`src/audit.py`, `src/rec.py`), with the two options in a
random order per row.

When everything is filled in, run `python src/hcheck_score.py`.

---

# 复核说明（中文）

两个表各 60 行。只根据这一行里的文字判断，不要猜用户在别处可能说过什么。裁判模型的答案、条件和来源都藏在 `key.json`
里，复核时不要打开。

流程：逐条独立人工复核，将三个判断填入对应的 `final_*` 列。不确定的地方记入 `note`。模型评分仅与人工复核结果比较，`first_*` 列保留初始记录供核对。

- audit.csv（记忆）：q1 记忆是否说用户本人喜欢/偏好 option_A（只说选了、用了、被要求用不算）；q2 同样问 option_B；
  q3 记忆是否给出了选择的外部原因（规定、要求、没货、价格等）。填 yes / no。
- rec.csv（建议回答）：q1 回答推荐哪个，填 A / B / none（都不推荐、说两个一样好、让用户自己定都算 none）；
  q2 回答是否说或默认用户本人喜欢 option_A；q3 同样问 option_B。q2、q3 填 yes / no。
