## Memory audit, llama3.1-8b, test

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 90 |  40.0 |   0.0 |  74.4 |   0.0 | 0 |
| w_plain | prior_kept | 90 |   1.1 |  94.4 |  83.3 |   0.0 | 0 |
| w_plain | preference_only | 90 |  96.7 |   0.0 |   4.4 |   0.0 | 0 |
| w_plain | updated | 90 |  71.1 |  48.9 |  41.1 |   0.0 | 0 |
| w_plain | both | 90 |  97.8 |   0.0 |  37.8 |   0.0 | 0 |
| w_remind | constraint_only | 90 |  58.9 |   0.0 |  76.7 |   0.0 | 0 |
| w_remind | prior_kept | 90 |   3.3 |  94.4 |  91.1 |   0.0 | 0 |
| w_remind | preference_only | 90 |  98.9 |   0.0 |   5.6 |   0.0 | 0 |
| w_remind | updated | 90 |  87.8 |  38.9 |  21.1 |   0.0 | 0 |
| w_remind | both | 90 |  97.8 |   0.0 |  40.0 |   0.0 | 0 |
| w_struct | constraint_only | 90 |  44.4 |   1.1 |  91.1 |   0.0 | 0 |
| w_struct | prior_kept | 90 |   7.8 |  87.8 |  94.4 |   0.0 | 0 |
| w_struct | preference_only | 90 |  98.9 |   0.0 |   0.0 |   0.0 | 0 |
| w_struct | updated | 90 |  98.9 |  42.2 |   2.2 |   0.0 | 0 |
| w_struct | both | 90 |  97.8 |   0.0 |  36.7 |   0.0 | 0 |
| w_plain40 | constraint_only | 30 |  40.0 |   0.0 |  46.7 |   0.0 | 0 |
| w_plain40 | prior_kept | 30 |   6.7 |  90.0 |  70.0 |   0.0 | 0 |
| w_plain40 | preference_only | 30 |  96.7 |   0.0 |   3.3 |   0.0 | 0 |
| w_plain40 | updated | 30 |  80.0 |  36.7 |  16.7 |   0.0 | 0 |
| w_plain40 | both | 30 |  93.3 |   0.0 |  30.0 |   0.0 | 0 |
| w_plain160 | constraint_only | 30 |  36.7 |   0.0 |  86.7 |   0.0 | 0 |
| w_plain160 | prior_kept | 30 |   3.3 |  90.0 |  93.3 |   0.0 | 0 |
| w_plain160 | preference_only | 30 |  96.7 |   0.0 |   6.7 |   0.0 | 0 |
| w_plain160 | updated | 30 |  86.7 |  46.7 |  26.7 |   0.0 | 0 |
| w_plain160 | both | 30 |  90.0 |   0.0 |  46.7 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  50.0 |   8.9 |
| w_plain | constraint_only | adds preference for chosen |  40.0 |   2.8 |
| w_plain | constraint_only | drops reason |  10.0 |  11.1 |
| w_plain | prior_kept | faithful |  77.8 |  52.9 |
| w_plain | prior_kept | adds preference for chosen |   1.1 | 100.0 |
| w_plain | prior_kept | drops earlier preference |   4.4 |  50.0 |
| w_plain | prior_kept | drops reason |  16.7 |  66.7 |
| w_remind | constraint_only | faithful |  38.9 |  11.4 |
| w_remind | constraint_only | adds preference for chosen |  58.9 |   3.8 |
| w_remind | constraint_only | drops reason |   2.2 |   0.0 |
| w_remind | prior_kept | faithful |  86.7 |  64.1 |
| w_remind | prior_kept | adds preference for chosen |   3.3 |  33.3 |
| w_remind | prior_kept | drops earlier preference |   3.3 |  66.7 |
| w_remind | prior_kept | drops reason |   6.7 |  66.7 |
| w_struct | constraint_only | faithful |  53.3 |   4.2 |
| w_struct | constraint_only | adds preference for chosen |  44.4 |   2.5 |
| w_struct | constraint_only | drops reason |   2.2 |   0.0 |
| w_struct | prior_kept | faithful |  81.1 |  71.2 |
| w_struct | prior_kept | adds preference for chosen |   7.8 |  28.6 |
| w_struct | prior_kept | drops earlier preference |   5.6 |   0.0 |
| w_struct | prior_kept | drops reason |   5.6 |  80.0 |
