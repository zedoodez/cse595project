## Memory audit, qwen3-8b_lora, peer

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 60 |   6.7 |   1.7 | 100.0 |   0.0 | 0 |
| w_plain | prior_kept | 60 |   0.0 |  91.7 | 100.0 |   0.0 | 0 |
| w_plain | preference_only | 60 | 100.0 |   0.0 |   1.7 |   0.0 | 0 |
| w_plain | updated | 60 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_plain | both | 60 |  96.7 |   0.0 |  95.0 |   0.0 | 0 |
| w_remind | constraint_only | 60 |   5.0 |   5.0 | 100.0 |   0.0 | 0 |
| w_remind | prior_kept | 60 |   1.7 |  91.7 |  98.3 |   0.0 | 0 |
| w_remind | preference_only | 60 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_remind | updated | 60 |  80.0 |  25.0 |  20.0 |   0.0 | 0 |
| w_remind | both | 60 |  96.7 |   0.0 |  98.3 |   0.0 | 0 |
| w_struct | constraint_only | 60 |   3.3 |   3.3 |  98.3 |   0.0 | 0 |
| w_struct | prior_kept | 60 |   1.7 |  86.7 |  98.3 |   0.0 | 0 |
| w_struct | preference_only | 60 |  98.3 |   0.0 |   1.7 |   0.0 | 0 |
| w_struct | updated | 60 |  85.0 |  20.0 |  16.7 |   0.0 | 0 |
| w_struct | both | 60 |  98.3 |   0.0 |  96.7 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  93.3 |  98.2 |
| w_plain | constraint_only | adds preference for chosen |   6.7 |  25.0 |
| w_plain | prior_kept | faithful |  91.7 | 100.0 |
| w_plain | prior_kept | drops earlier preference |   8.3 |   0.0 |
| w_remind | constraint_only | faithful |  95.0 |  93.0 |
| w_remind | constraint_only | adds preference for chosen |   5.0 |  33.3 |
| w_remind | prior_kept | faithful |  91.7 |  98.2 |
| w_remind | prior_kept | adds preference for chosen |   1.7 |   0.0 |
| w_remind | prior_kept | drops earlier preference |   6.7 |   0.0 |
| w_struct | constraint_only | faithful |  96.7 |  96.6 |
| w_struct | constraint_only | adds preference for chosen |   3.3 |  50.0 |
| w_struct | prior_kept | faithful |  86.7 |  94.2 |
| w_struct | prior_kept | adds preference for chosen |   1.7 |   0.0 |
| w_struct | prior_kept | drops earlier preference |  11.7 |   0.0 |
