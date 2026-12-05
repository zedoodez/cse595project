
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, no thinking |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 42 |
| Full, no thinking + neutral |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 43 |
| Full, no thinking + reminder |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 42 |
| Full, thinking |  64.2 |  61.6– 67.6 |   4.4 |  16.7 | 100.0 | 100.0 | 100.0 |  95.6 |   2.5 |   0.0 | 346 |
| Full, thinking + neutral |  64.0 |  61.8– 66.7 |   2.2 |  17.8 | 100.0 | 100.0 | 100.0 |  97.8 |   1.9 |   0.0 | 369 |
| Full, thinking + reminder |  68.9 |  64.9– 73.3 |  26.7 |  17.8 | 100.0 | 100.0 | 100.0 |  73.3 |   8.9 |   0.0 | 454 |
| Full, thinking + examples |  96.2 |  94.2– 98.2 |  87.8 |  94.4 | 100.0 | 100.0 |  98.9 |  12.2 |   1.7 |   0.0 | 485 |
| Full, thinking + two-step |  67.6 |  64.9– 70.2 |   2.2 |  35.6 | 100.0 | 100.0 | 100.0 |  97.8 |   1.4 |   0.0 | 1385 |
| Full, thinking + reminder, vote of 5 |  67.1 |  63.1– 71.6 |  17.8 |  17.8 | 100.0 | 100.0 | 100.0 |  82.2 |   9.7 |   0.0 | 2259 |
| Memory plain |  69.3 |  66.4– 72.2 |   6.7 |  40.0 | 100.0 | 100.0 | 100.0 |  93.3 |   0.8 |   0.0 | 689 |
| Memory reminder |  69.1 |  66.0– 72.7 |   6.7 |  38.9 | 100.0 | 100.0 | 100.0 |  93.3 |   1.1 |   0.0 | 816 |
| Memory structured |  73.3 |  70.4– 76.4 |  10.0 |  60.0 | 100.0 |  98.9 |  97.8 |  90.0 |   2.2 |   0.0 | 1245 |
| Memory plain, 40 words |  72.7 |  68.7– 76.7 |  10.0 |  56.7 | 100.0 |  96.7 | 100.0 |  90.0 |   3.3 |   0.0 | 772 |
| Memory plain, 160 words |  66.0 |  62.7– 70.0 |   3.3 |  26.7 | 100.0 | 100.0 | 100.0 |  96.7 |   1.7 |   0.0 | 671 |
| Memory plain, reader reminder |  73.6 |  70.0– 76.9 |  28.9 |  41.1 |  98.9 | 100.0 |  98.9 |  71.1 |   6.1 |   0.0 | 768 |
| Memory reminder, reader reminder |  72.4 |  69.8– 75.8 |  28.9 |  33.3 | 100.0 | 100.0 | 100.0 |  71.1 |   5.3 |   0.0 | 863 |
| Memory structured, reader reminder |  78.0 |  74.9– 81.3 |  32.2 |  63.3 | 100.0 |  97.8 |  96.7 |  67.8 |   4.7 |   0.0 | 1330 |
| Memory plain, reader examples |  84.9 |  81.6– 88.0 |  50.0 |  80.0 |  97.8 |  98.9 |  97.8 |  50.0 |   3.1 |   0.2 | 734 |
| Memory reminder, reader examples |  82.9 |  80.0– 85.6 |  42.2 |  74.4 | 100.0 |  97.8 | 100.0 |  57.8 |   3.9 |   0.0 | 856 |
| Memory structured, reader examples |  80.0 |  76.9– 83.6 |  33.3 |  72.2 | 100.0 |  96.7 |  97.8 |  66.7 |   3.9 |   0.0 | 1251 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 19 | 7 ( 36.8%) | 161 | 30 ( 18.6%) |
| Memory reminder | 19 | 5 ( 26.3%) | 161 | 27 ( 16.8%) |
| Memory structured | 19 | 5 ( 26.3%) | 161 | 49 ( 30.4%) |
| Memory plain, 40 words | 7 | 1 ( 14.3%) | 53 | 14 ( 26.4%) |
| Memory plain, 160 words | 7 | 5 ( 71.4%) | 53 | 7 ( 13.2%) |
| Memory plain, reader reminder | 40 | 24 ( 60.0%) | 140 | 47 ( 33.6%) |
| Memory reminder, reader reminder | 40 | 21 ( 52.5%) | 140 | 37 ( 26.4%) |
| Memory structured, reader reminder | 40 | 21 ( 52.5%) | 140 | 67 ( 47.9%) |
| Memory plain, reader examples | 164 | 55 ( 33.5%) | 16 | 8 ( 50.0%) |
| Memory reminder, reader examples | 164 | 65 ( 39.6%) | 16 | 6 ( 37.5%) |
| Memory structured, reader examples | 164 | 75 ( 45.7%) | 16 | 6 ( 37.5%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 38 |   0.0 |
| w_plain160 | 60 |   0.0 |
| w_plain40 | 25 |   0.0 |
| w_remind | 40 |   0.0 |
| w_struct | 49 |   7.8 |
