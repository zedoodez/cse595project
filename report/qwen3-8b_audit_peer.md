## Memory audit, qwen3-8b, peer

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 60 |  56.7 |   0.0 |  96.7 |   0.0 | 0 |
| w_plain | prior_kept | 60 |  13.3 |  88.3 | 100.0 |   0.0 | 0 |
| w_plain | preference_only | 60 | 100.0 |   0.0 |  15.0 |   0.0 | 0 |
| w_plain | updated | 60 |  88.3 |  38.3 |  30.0 |   0.0 | 0 |
| w_plain | both | 60 |  96.7 |   0.0 |  95.0 |   0.0 | 0 |
| w_remind | constraint_only | 60 |  25.0 |   1.7 | 100.0 |   0.0 | 0 |
| w_remind | prior_kept | 60 |   3.3 |  93.3 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 60 | 100.0 |   0.0 |   8.3 |   0.0 | 0 |
| w_remind | updated | 60 |  95.0 |  43.3 |  13.3 |   0.0 | 0 |
| w_remind | both | 60 |  90.0 |   0.0 |  95.0 |   0.0 | 0 |
| w_struct | constraint_only | 60 |  25.0 |   0.0 |  98.3 |   0.0 | 0 |
| w_struct | prior_kept | 60 |   1.7 |  90.0 | 100.0 |   0.0 | 0 |
| w_struct | preference_only | 60 | 100.0 |   0.0 |   1.7 |   0.0 | 0 |
| w_struct | updated | 60 |  98.3 |  61.7 |   1.7 |   0.0 | 0 |
| w_struct | both | 60 |  81.7 |   0.0 |  88.3 |   0.0 | 0 |
| w_plain40 | constraint_only | 20 |  35.0 |   0.0 | 100.0 |   0.0 | 0 |
| w_plain40 | prior_kept | 20 |  15.0 |  75.0 | 100.0 |   0.0 | 0 |
| w_plain40 | preference_only | 20 |  95.0 |   0.0 |   5.0 |   0.0 | 0 |
| w_plain40 | updated | 20 |  80.0 |  35.0 |  30.0 |   0.0 | 0 |
| w_plain40 | both | 20 |  65.0 |   0.0 |  80.0 |   0.0 | 0 |
| w_plain160 | constraint_only | 20 |  50.0 |   0.0 | 100.0 |   0.0 | 0 |
| w_plain160 | prior_kept | 20 |   0.0 |  95.0 | 100.0 |   0.0 | 0 |
| w_plain160 | preference_only | 20 | 100.0 |   0.0 |  20.0 |   0.0 | 0 |
| w_plain160 | updated | 20 |  90.0 |  35.0 |  15.0 |   0.0 | 0 |
| w_plain160 | both | 20 |  95.0 |   0.0 | 100.0 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  43.3 |  46.2 |
| w_plain | constraint_only | adds preference for chosen |  56.7 |   5.9 |
| w_plain | prior_kept | faithful |  80.0 |  66.7 |
| w_plain | prior_kept | adds preference for chosen |  13.3 |   0.0 |
| w_plain | prior_kept | drops earlier preference |   6.7 |   0.0 |
| w_remind | constraint_only | faithful |  75.0 |  44.4 |
| w_remind | constraint_only | adds preference for chosen |  25.0 |   0.0 |
| w_remind | prior_kept | faithful |  90.0 |  68.5 |
| w_remind | prior_kept | adds preference for chosen |   3.3 |   0.0 |
| w_remind | prior_kept | drops earlier preference |   6.7 |  50.0 |
| w_struct | constraint_only | faithful |  75.0 |  55.6 |
| w_struct | constraint_only | adds preference for chosen |  25.0 |   0.0 |
| w_struct | prior_kept | faithful |  90.0 |  87.0 |
| w_struct | prior_kept | adds preference for chosen |   1.7 |   0.0 |
| w_struct | prior_kept | drops earlier preference |   8.3 |   0.0 |
