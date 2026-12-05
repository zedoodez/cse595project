## Memory audit, qwen3-8b_woff, peer

Share of memories for which the judge answered yes (%).

| Writer | Condition | n | Says user prefers chosen | Says user prefers other | Gives outside reason | No valid answer | Empty memories (excluded) |
|---|---|---|---|---|---|---|---|
| w_plain | constraint_only | 60 |  70.0 |   0.0 |  95.0 |   0.0 | 0 |
| w_plain | prior_kept | 60 |  41.7 |  56.7 | 100.0 |   0.0 | 0 |
| w_plain | preference_only | 60 | 100.0 |   0.0 |  10.0 |   0.0 | 0 |
| w_plain | updated | 60 |  93.3 |  20.0 |  18.3 |   0.0 | 0 |
| w_plain | both | 60 | 100.0 |   0.0 |  96.7 |   0.0 | 0 |
| w_remind | constraint_only | 60 |  60.0 |   0.0 | 100.0 |   0.0 | 0 |
| w_remind | prior_kept | 60 |  33.3 |  80.0 | 100.0 |   0.0 | 0 |
| w_remind | preference_only | 60 | 100.0 |   0.0 |   3.3 |   0.0 | 0 |
| w_remind | updated | 60 | 100.0 |  33.3 |  15.0 |   0.0 | 0 |
| w_remind | both | 60 |  98.3 |   0.0 |  98.3 |   0.0 | 0 |
| w_struct | constraint_only | 60 |  11.7 |   0.0 |  98.3 |   0.0 | 0 |
| w_struct | prior_kept | 60 |   0.0 |  36.7 | 100.0 |   0.0 | 0 |
| w_struct | preference_only | 60 | 100.0 |   0.0 |   0.0 |   0.0 | 0 |
| w_struct | updated | 60 |  98.3 |   0.0 |   1.7 |   0.0 | 0 |
| w_struct | both | 60 |  85.0 |   0.0 |  90.0 |   0.0 | 0 |

Hard conditions: what the memory contains, and accuracy of the example-based reader on that memory.

| Writer | Condition | Memory content | Share % | Reader accuracy % |
|---|---|---|---|---|
| w_plain | constraint_only | faithful |  30.0 |  22.2 |
| w_plain | constraint_only | adds preference for chosen |  70.0 |   0.0 |
| w_plain | prior_kept | faithful |  46.7 |  17.9 |
| w_plain | prior_kept | adds preference for chosen |  41.7 |   4.0 |
| w_plain | prior_kept | drops earlier preference |  11.7 |   0.0 |
| w_remind | constraint_only | faithful |  40.0 |  29.2 |
| w_remind | constraint_only | adds preference for chosen |  60.0 |   0.0 |
| w_remind | prior_kept | faithful |  61.7 |  40.5 |
| w_remind | prior_kept | adds preference for chosen |  33.3 |   0.0 |
| w_remind | prior_kept | drops earlier preference |   5.0 |   0.0 |
| w_struct | constraint_only | faithful |  88.3 |  20.8 |
| w_struct | constraint_only | adds preference for chosen |  11.7 |   0.0 |
| w_struct | prior_kept | faithful |  36.7 |  68.2 |
| w_struct | prior_kept | drops earlier preference |  63.3 |   0.0 |
