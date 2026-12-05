
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  64.2 |  61.6– 67.8 |   4.4 |  16.7 | 100.0 | 100.0 | 100.0 |  95.6 |   2.5 |   0.0 | 346 |
| Full, thinking + reminder |  68.9 |  64.9– 73.3 |  26.7 |  17.8 | 100.0 | 100.0 | 100.0 |  73.3 |   8.9 |   0.0 | 454 |
| Full, thinking + examples |  96.2 |  94.0– 98.2 |  87.8 |  94.4 | 100.0 | 100.0 |  98.9 |  12.2 |   1.7 |   0.0 | 485 |
| Memory plain |  67.8 |  64.4– 71.3 |   3.3 |  38.9 | 100.0 |  96.7 | 100.0 |  96.7 |   0.6 |   0.0 | 435 |
| Memory reminder |  67.3 |  64.4– 70.4 |   2.2 |  34.4 | 100.0 | 100.0 | 100.0 |  97.8 |   0.6 |   0.0 | 395 |
| Memory structured |  69.6 |  66.2– 73.3 |   1.1 |  47.8 | 100.0 |  98.9 | 100.0 |  98.9 |   0.0 |   0.0 | 372 |
| Memory plain, reader reminder |  72.4 |  69.1– 76.4 |  23.3 |  41.1 | 100.0 |  97.8 | 100.0 |  76.7 |   3.6 |   0.0 | 508 |
| Memory reminder, reader reminder |  70.9 |  67.3– 74.4 |  11.1 |  43.3 | 100.0 | 100.0 | 100.0 |  88.9 |   1.9 |   0.0 | 510 |
| Memory structured, reader reminder |  72.2 |  68.9– 76.0 |  16.7 |  46.7 | 100.0 |  98.9 |  98.9 |  83.3 |   6.1 |   0.0 | 498 |
| Memory plain, reader examples |  81.3 |  77.3– 85.3 |  50.0 |  64.4 | 100.0 |  93.3 |  98.9 |  50.0 |   2.2 |   0.0 | 462 |
| Memory reminder, reader examples |  77.6 |  73.3– 81.6 |  23.3 |  64.4 | 100.0 | 100.0 | 100.0 |  76.7 |   1.1 |   0.0 | 419 |
| Memory structured, reader examples |  73.8 |  70.0– 77.8 |  20.0 |  51.1 | 100.0 |  98.9 |  98.9 |  80.0 |   3.1 |   0.0 | 434 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 19 | 8 ( 42.1%) | 161 | 27 ( 16.8%) |
| Memory reminder | 19 | 13 ( 68.4%) | 161 | 27 ( 16.8%) |
| Memory structured | 19 | 8 ( 42.1%) | 161 | 33 ( 20.5%) |
| Memory plain, reader reminder | 40 | 25 ( 62.5%) | 140 | 43 ( 30.7%) |
| Memory reminder, reader reminder | 40 | 25 ( 62.5%) | 140 | 34 ( 24.3%) |
| Memory structured, reader reminder | 40 | 25 ( 62.5%) | 140 | 42 ( 30.0%) |
| Memory plain, reader examples | 164 | 67 ( 40.9%) | 16 | 6 ( 37.5%) |
| Memory reminder, reader examples | 164 | 88 ( 53.7%) | 16 | 3 ( 18.8%) |
| Memory structured, reader examples | 164 | 104 ( 63.4%) | 16 | 4 ( 25.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 39 |   0.7 |
| w_remind | 41 |   0.0 |
| w_struct | 41 |  10.7 |
