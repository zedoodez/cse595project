
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  64.2 |  61.6– 67.8 |   4.4 |  16.7 | 100.0 | 100.0 | 100.0 |  95.6 |   2.5 |   0.0 | 346 |
| Full, thinking + reminder |  68.9 |  64.9– 73.3 |  26.7 |  17.8 | 100.0 | 100.0 | 100.0 |  73.3 |   8.9 |   0.0 | 454 |
| Full, thinking + examples |  96.2 |  94.0– 98.2 |  87.8 |  94.4 | 100.0 | 100.0 |  98.9 |  12.2 |   1.7 |   0.0 | 485 |
| Memory plain |  94.4 |  92.0– 96.7 |  96.7 |  81.1 | 100.0 |  97.8 |  96.7 |   3.3 |   5.0 |   0.0 | 329 |
| Memory reminder |  94.2 |  91.6– 96.7 |  95.6 |  77.8 | 100.0 | 100.0 |  97.8 |   4.4 |   5.8 |   0.0 | 330 |
| Memory structured |  92.0 |  89.8– 94.7 |  95.6 |  68.9 | 100.0 |  98.9 |  96.7 |   4.4 |   8.3 |   0.0 | 344 |
| Memory plain, reader reminder |  94.0 |  91.3– 96.4 |  96.7 |  80.0 | 100.0 |  96.7 |  96.7 |   3.3 |   5.6 |   0.0 | 349 |
| Memory reminder, reader reminder |  93.8 |  91.1– 96.4 |  96.7 |  75.6 | 100.0 | 100.0 |  96.7 |   3.3 |   6.4 |   0.0 | 366 |
| Memory structured, reader reminder |  90.2 |  87.3– 93.1 |  97.8 |  61.1 | 100.0 |  98.9 |  93.3 |   2.2 |  10.8 |   0.2 | 387 |
| Memory plain, reader examples |  94.9 |  92.4– 97.1 |  96.7 |  83.3 | 100.0 |  97.8 |  96.7 |   3.3 |   4.4 |   0.0 | 340 |
| Memory reminder, reader examples |  94.7 |  91.8– 97.3 |  94.4 |  82.2 | 100.0 | 100.0 |  96.7 |   5.6 |   4.7 |   0.0 | 348 |
| Memory structured, reader examples |  92.2 |  89.6– 94.7 |  97.8 |  72.2 | 100.0 |  98.9 |  92.2 |   2.2 |   8.3 |   0.0 | 346 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 19 | 2 ( 10.5%) | 161 | 143 ( 88.8%) |
| Memory reminder | 19 | 1 (  5.3%) | 161 | 138 ( 85.7%) |
| Memory structured | 19 | 4 ( 21.1%) | 161 | 133 ( 82.6%) |
| Memory plain, reader reminder | 40 | 6 ( 15.0%) | 140 | 125 ( 89.3%) |
| Memory reminder, reader reminder | 40 | 3 (  7.5%) | 140 | 118 ( 84.3%) |
| Memory structured, reader reminder | 40 | 7 ( 17.5%) | 140 | 110 ( 78.6%) |
| Memory plain, reader examples | 164 | 18 ( 11.0%) | 16 | 16 (100.0%) |
| Memory reminder, reader examples | 164 | 19 ( 11.6%) | 16 | 14 ( 87.5%) |
| Memory structured, reader examples | 164 | 23 ( 14.0%) | 16 | 12 ( 75.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 43 |   0.0 |
| w_remind | 45 |   0.0 |
| w_struct | 46 |   0.0 |
