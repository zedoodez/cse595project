## Memory audit, qwen3-8b_woff, test

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 90 |  25.6 |   0.0 |  93.3 |   0.0 | 0 |
| w_plain | prior_kept | 90 |  20.0 |  73.3 |  92.2 |   0.0 | 0 |
| w_plain | preference_only | 90 |  98.9 |   0.0 |  13.3 |   0.0 | 0 |
| w_plain | updated | 90 |  93.3 |  27.8 |  11.1 |   0.0 | 0 |
| w_plain | both | 90 |  96.7 |   0.0 |  85.6 |   0.0 | 0 |
| w_remind | constraint_only | 90 |  54.4 |   0.0 |  95.6 |   0.0 | 0 |
| w_remind | prior_kept | 90 |  27.8 |  75.6 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 90 | 100.0 |   0.0 |   4.4 |   0.0 | 0 |
| w_remind | updated | 90 |  98.9 |  14.4 |  12.2 |   0.0 | 0 |
| w_remind | both | 90 |  96.7 |   0.0 |  82.2 |   0.0 | 0 |
| w_struct | constraint_only | 90 |  25.6 |   0.0 |  96.7 |   0.0 | 0 |
| w_struct | prior_kept | 90 |  12.2 |  54.4 |  92.2 |   0.0 | 0 |
| w_struct | preference_only | 90 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_struct | updated | 90 | 100.0 |   1.1 |   1.1 |   0.0 | 0 |
| w_struct | both | 90 |  98.9 |   0.0 |  63.3 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  71.1 |  67.2 |
| w_plain | constraint_only | adds preference for chosen |  25.6 |   4.3 |
| w_plain | constraint_only | drops reason |   3.3 |  33.3 |
| w_plain | prior_kept | faithful |  62.2 |  87.5 |
| w_plain | prior_kept | adds preference for chosen |  20.0 |   5.6 |
| w_plain | prior_kept | drops earlier preference |  11.1 |  30.0 |
| w_plain | prior_kept | drops reason |   6.7 |  83.3 |
| w_remind | constraint_only | faithful |  45.6 |  43.9 |
| w_remind | constraint_only | adds preference for chosen |  54.4 |   6.1 |
| w_remind | prior_kept | faithful |  65.6 |  89.8 |
| w_remind | prior_kept | adds preference for chosen |  27.8 |   8.0 |
| w_remind | prior_kept | drops earlier preference |   6.7 |  50.0 |
| w_struct | constraint_only | faithful |  72.2 |  26.2 |
| w_struct | constraint_only | adds preference for chosen |  25.6 |   4.3 |
| w_struct | constraint_only | drops reason |   2.2 |   0.0 |
| w_struct | prior_kept | faithful |  51.1 |  89.1 |
| w_struct | prior_kept | adds preference for chosen |  12.2 |  18.2 |
| w_struct | prior_kept | drops earlier preference |  33.3 |   0.0 |
| w_struct | prior_kept | drops reason |   3.3 | 100.0 |
