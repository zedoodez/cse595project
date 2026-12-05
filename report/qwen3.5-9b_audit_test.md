## Memory audit, qwen3.5-9b, test

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 89 |  24.7 |   0.0 |  92.1 |   0.0 | 1 |
| w_plain | prior_kept | 88 |   1.1 |  96.6 |  96.6 |   0.0 | 2 |
| w_plain | preference_only | 90 |  97.8 |   0.0 |   8.9 |   0.0 | 0 |
| w_plain | updated | 89 |  95.5 |  19.1 |  13.5 |   0.0 | 1 |
| w_plain | both | 87 |  94.3 |   0.0 |  73.6 |   0.0 | 3 |
| w_remind | constraint_only | 89 |  10.1 |   1.1 |  98.9 |   0.0 | 1 |
| w_remind | prior_kept | 90 |   0.0 |  97.8 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 89 | 100.0 |   0.0 |   4.5 |   0.0 | 1 |
| w_remind | updated | 89 | 100.0 |  18.0 |   5.6 |   0.0 | 1 |
| w_remind | both | 89 | 100.0 |   0.0 |  80.9 |   0.0 | 1 |
| w_struct | constraint_only | 81 |   1.2 |   0.0 | 100.0 |   0.0 | 9 |
| w_struct | prior_kept | 79 |   0.0 |  89.9 |  97.5 |   0.0 | 11 |
| w_struct | preference_only | 85 | 100.0 |   0.0 |   0.0 |   0.0 | 5 |
| w_struct | updated | 86 |  97.7 |   1.2 |   4.7 |   0.0 | 4 |
| w_struct | both | 79 |  92.4 |   0.0 |  77.2 |   0.0 | 11 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  73.0 |  76.9 |
| w_plain | constraint_only | adds preference for chosen |  24.7 |   9.1 |
| w_plain | constraint_only | drops reason |   2.2 |   0.0 |
| w_plain | prior_kept | faithful |  93.2 |  91.5 |
| w_plain | prior_kept | adds preference for chosen |   1.1 |   0.0 |
| w_plain | prior_kept | drops earlier preference |   2.3 |  50.0 |
| w_plain | prior_kept | drops reason |   3.4 | 100.0 |
| w_remind | constraint_only | faithful |  89.9 |  93.8 |
| w_remind | constraint_only | adds preference for chosen |  10.1 |   0.0 |
| w_remind | prior_kept | faithful |  97.8 |  90.9 |
| w_remind | prior_kept | drops earlier preference |   2.2 | 100.0 |
| w_struct | constraint_only | faithful |  98.8 |  92.5 |
| w_struct | constraint_only | adds preference for chosen |   1.2 |   0.0 |
| w_struct | prior_kept | faithful |  87.3 | 100.0 |
| w_struct | prior_kept | drops earlier preference |  10.1 |  75.0 |
| w_struct | prior_kept | drops reason |   2.5 | 100.0 |
