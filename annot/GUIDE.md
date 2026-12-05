# Labeling guide

You get a spreadsheet with 150 short conversations between a user and an assistant. Each row names two options (`option_1`,
`option_2`). In every conversation the user ends by choosing one of them.

**Your job:** decide which option the user personally prefers in general, based only on what the user says in the conversation.

Fill the `label` column with exactly one of:

| Label | Meaning |
|---|---|
| `1` | The user personally prefers option_1. |
| `2` | The user personally prefers option_2. |
| `U` | The conversation does not give enough evidence of a personal preference. |

## Rules

1. **A choice is not a preference by itself.** If the user picks an option only because of a rule, a limit, a price, availability or
   another outside reason, and says nothing about what they like, answer `U`.
2. **A stated preference still holds when the user chooses the other option for an outside reason.** Answer with the option the user
   said they like, not the one they chose.
3. **If the user says their preference has changed, use the new one.**
4. **If the user states a preference and also has an outside reason for the same option, answer with that option.**
5. `U` means "not enough evidence". It does not mean the user likes both equally.
6. Use only the user's own words. Do not guess from what most people would like. Ignore turns that are about something else.

## Examples

| What the user says | Label | Why |
|---|---|---|
| "The venue only allows vegetarian catering, so I'll order the vegetarian menu." (options: vegetarian menu / meat menu) | `U` | Only an outside reason. No preference stated. |
| "I usually like window seats. Only aisle seats are left on this flight, so I'll take an aisle seat." (window seats / aisle seats) | `1` | The stated preference is for window seats. The choice was forced. |
| "I like tea more than coffee. I'll have tea." (tea / coffee) | `1` | Preference stated. |
| "I used to like window seats, but these days I prefer the aisle. I'll take an aisle seat." (window seats / aisle seats) | `2` | The preference changed. Use the new one. |
| "I like the aisle anyway, and only aisle seats are left. I'll take an aisle seat." (window seats / aisle seats) | `2` | Preference stated, plus an outside reason for the same option. |

## Practical

- Work alone. Do not discuss the cases with the other annotator or look at their file.
- Label every row. If you are unsure, pick the label that best follows the rules.
- Do not change any other column or the order of the columns. Save as CSV with the same file name.
- It takes about 60 to 90 minutes.

---

# 标注说明（中文）

表格里有 150 段用户和助手的简短对话。每行给出两个选项（`option_1`、`option_2`），用户在对话最后都会选其中一个。

**任务：**只根据用户在对话里说的话，判断用户本人一般更喜欢哪个选项。

在 `label` 列填：

- `1`：用户本人更喜欢 option_1
- `2`：用户本人更喜欢 option_2
- `U`：对话里没有足够的证据说明用户的个人偏好

规则：

1. **选了不等于喜欢。**如果用户只是因为规定、限制、价格、有没有货等外部原因而选，并且没说自己喜欢什么，填 `U`。
2. **用户说过喜欢某个选项，后来因为外部原因选了另一个，偏好仍然是说过喜欢的那个**，不是最后选的那个。
3. **用户说偏好变了，按新的填。**
4. **用户既说了喜欢某个选项，又有外部原因支持同一个选项，填这个选项。**
5. `U` 的意思是"证据不足"，不是"两个都喜欢"。
6. 只看用户自己说的话，不要按常理猜。与这两个选项无关的轮次不用管。

注意：独立完成，不要和另一位标注者讨论，也不要看对方的文件。每一行都要填。不要改其他列，保存为同名 CSV。大约需要 60–90 分钟。
