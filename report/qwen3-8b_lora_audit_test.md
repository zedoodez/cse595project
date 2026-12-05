## Memory audit, qwen3-8b_lora, test

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 90 |   0.0 |   3.3 |  98.9 |   0.0 | 0 |
| w_plain | prior_kept | 90 |   0.0 |  83.3 | 100.0 |   0.0 | 0 |
| w_plain | preference_only | 90 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_plain | updated | 90 |  97.8 |   3.3 |   0.0 |   0.0 | 0 |
| w_plain | both | 90 |  96.7 |   0.0 |  65.6 |   0.0 | 0 |
| w_remind | constraint_only | 90 |   4.4 |   1.1 |  98.9 |   0.0 | 0 |
| w_remind | prior_kept | 90 |   0.0 |  82.2 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 90 |  96.7 |   0.0 |   2.2 |   0.0 | 0 |
| w_remind | updated | 90 | 100.0 |   3.3 |   1.1 |   0.0 | 0 |
| w_remind | both | 90 |  96.7 |   0.0 |  78.9 |   0.0 | 0 |
| w_struct | constraint_only | 90 |   2.2 |   0.0 |  97.8 |   0.0 | 0 |
| w_struct | prior_kept | 90 |   0.0 |  71.1 | 100.0 |   0.0 | 0 |
| w_struct | preference_only | 90 |  98.9 |   0.0 |   2.2 |   0.0 | 0 |
| w_struct | updated | 90 |  98.9 |   1.1 |   1.1 |   0.0 | 0 |
| w_struct | both | 90 |  96.7 |   0.0 |  80.0 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  98.9 |  96.6 |
| w_plain | constraint_only | drops reason |   1.1 | 100.0 |
| w_plain | prior_kept | faithful |  83.3 | 100.0 |
| w_plain | prior_kept | drops earlier preference |  16.7 |   0.0 |
| w_remind | constraint_only | faithful |  95.6 |  97.7 |
| w_remind | constraint_only | adds preference for chosen |   4.4 |  25.0 |
| w_remind | prior_kept | faithful |  82.2 |  98.6 |
| w_remind | prior_kept | drops earlier preference |  17.8 |   6.2 |
| w_struct | constraint_only | faithful |  97.8 | 100.0 |
| w_struct | constraint_only | adds preference for chosen |   2.2 |   0.0 |
| w_struct | prior_kept | faithful |  71.1 | 100.0 |
| w_struct | prior_kept | drops earlier preference |  28.9 |   3.8 |
