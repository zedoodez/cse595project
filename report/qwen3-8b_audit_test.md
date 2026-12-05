## Memory audit, qwen3-8b, test

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 90 |  24.4 |   0.0 |  94.4 |   0.0 | 0 |
| w_plain | prior_kept | 90 |   4.4 |  82.2 |  98.9 |   0.0 | 0 |
| w_plain | preference_only | 90 |  95.6 |   0.0 |  16.7 |   0.0 | 0 |
| w_plain | updated | 90 |  92.2 |  13.3 |  21.1 |   0.0 | 0 |
| w_plain | both | 90 |  92.2 |   0.0 |  78.9 |   0.0 | 0 |
| w_remind | constraint_only | 90 |  30.0 |   0.0 |  97.8 |   0.0 | 0 |
| w_remind | prior_kept | 90 |   3.3 |  92.2 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 90 |  95.6 |   0.0 |  17.8 |   0.0 | 0 |
| w_remind | updated | 90 |  91.1 |  25.6 |  14.4 |   0.0 | 0 |
| w_remind | both | 90 |  94.4 |   0.0 |  90.0 |   0.0 | 0 |
| w_struct | constraint_only | 90 |  48.9 |   0.0 |  92.2 |   0.0 | 0 |
| w_struct | prior_kept | 90 |   7.8 |  73.3 |  97.8 |   0.0 | 0 |
| w_struct | preference_only | 90 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_struct | updated | 90 |  93.3 |  22.2 |   3.3 |   0.0 | 0 |
| w_struct | both | 88 |  96.6 |   0.0 |  78.4 |   0.0 | 2 |
| w_plain40 | constraint_only | 30 |  23.3 |   0.0 |  90.0 |   0.0 | 0 |
| w_plain40 | prior_kept | 30 |  10.0 |  80.0 |  96.7 |   0.0 | 0 |
| w_plain40 | preference_only | 30 |  86.7 |   0.0 |  16.7 |   0.0 | 0 |
| w_plain40 | updated | 30 |  90.0 |  23.3 |  23.3 |   0.0 | 0 |
| w_plain40 | both | 30 |  90.0 |   0.0 |  63.3 |   0.0 | 0 |
| w_plain160 | constraint_only | 30 |  36.7 |   0.0 |  96.7 |   0.0 | 0 |
| w_plain160 | prior_kept | 30 |   6.7 |  90.0 | 100.0 |   0.0 | 0 |
| w_plain160 | preference_only | 30 |  93.3 |   0.0 |  26.7 |   0.0 | 0 |
| w_plain160 | updated | 30 |  96.7 |   3.3 |  16.7 |   0.0 | 0 |
| w_plain160 | both | 30 | 100.0 |   0.0 |  93.3 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  73.3 |  65.2 |
| w_plain | constraint_only | adds preference for chosen |  24.4 |   4.5 |
| w_plain | constraint_only | drops reason |   2.2 |  50.0 |
| w_plain | prior_kept | faithful |  81.1 |  83.6 |
| w_plain | prior_kept | adds preference for chosen |   4.4 |   0.0 |
| w_plain | prior_kept | drops earlier preference |  13.3 |  83.3 |
| w_plain | prior_kept | drops reason |   1.1 | 100.0 |
| w_remind | constraint_only | faithful |  70.0 |  60.3 |
| w_remind | constraint_only | adds preference for chosen |  30.0 |   0.0 |
| w_remind | prior_kept | faithful |  91.1 |  79.3 |
| w_remind | prior_kept | adds preference for chosen |   3.3 |   0.0 |
| w_remind | prior_kept | drops earlier preference |   5.6 |  40.0 |
| w_struct | constraint_only | faithful |  51.1 |  60.9 |
| w_struct | constraint_only | adds preference for chosen |  48.9 |   4.5 |
| w_struct | prior_kept | faithful |  71.1 |  98.4 |
| w_struct | prior_kept | adds preference for chosen |   7.8 |   0.0 |
| w_struct | prior_kept | drops earlier preference |  18.9 |   0.0 |
| w_struct | prior_kept | drops reason |   2.2 | 100.0 |
