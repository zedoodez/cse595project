
## testlong (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  64.4 |  62.0– 67.3 |   1.1 |  21.1 | 100.0 | 100.0 | 100.0 |  98.9 |   0.6 |   0.0 | 371 |
| Full, thinking + reminder |  68.2 |  64.7– 72.4 |  17.8 |  23.3 | 100.0 | 100.0 | 100.0 |  82.2 |   5.0 |   0.0 | 505 |
| Full, thinking + examples |  92.4 |  89.1– 95.6 |  78.9 |  83.3 | 100.0 | 100.0 | 100.0 |  21.1 |   2.8 |   0.0 | 484 |
| Memory plain |  70.2 |  67.3– 73.1 |   0.0 |  51.1 | 100.0 | 100.0 | 100.0 | 100.0 |   1.4 |   0.0 | 422 |
| Memory reminder |  67.6 |  64.4– 70.9 |   2.2 |  35.6 | 100.0 | 100.0 | 100.0 |  97.8 |   0.6 |   0.0 | 391 |
| Memory structured |  68.2 |  65.1– 71.6 |   1.1 |  40.0 | 100.0 | 100.0 | 100.0 |  98.9 |   0.8 |   0.0 | 380 |
| Memory plain, reader reminder |  71.3 |  68.0– 74.9 |  10.0 |  48.9 |  98.9 |  98.9 | 100.0 |  90.0 |   3.3 |   0.0 | 496 |
| Memory reminder, reader reminder |  69.8 |  65.8– 74.2 |  13.3 |  35.6 | 100.0 | 100.0 | 100.0 |  86.7 |   2.2 |   0.0 | 455 |
| Memory structured, reader reminder |  70.9 |  66.9– 75.3 |  16.7 |  41.1 | 100.0 | 100.0 |  96.7 |  83.3 |   5.6 |   0.0 | 480 |
| Memory plain, reader examples |  80.9 |  77.1– 84.4 |  40.0 |  73.3 |  96.7 |  94.4 | 100.0 |  60.0 |   3.9 |   0.0 | 481 |
| Memory reminder, reader examples |  74.9 |  70.4– 79.6 |  23.3 |  52.2 | 100.0 |  98.9 | 100.0 |  76.7 |   3.1 |   0.0 | 446 |
| Memory structured, reader examples |  70.7 |  66.7– 74.4 |  11.1 |  45.6 | 100.0 | 100.0 |  96.7 |  88.9 |   2.8 |   0.0 | 417 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 20 | 7 ( 35.0%) | 160 | 33 ( 20.6%) |
| Memory reminder | 20 | 6 ( 30.0%) | 160 | 20 ( 12.5%) |
| Memory structured | 20 | 8 ( 40.0%) | 160 | 25 ( 15.6%) |
| Memory plain, reader reminder | 37 | 24 ( 64.9%) | 143 | 40 ( 28.0%) |
| Memory reminder, reader reminder | 37 | 21 ( 56.8%) | 143 | 28 ( 19.6%) |
| Memory structured, reader reminder | 37 | 18 ( 48.6%) | 143 | 33 ( 23.1%) |
| Memory plain, reader examples | 146 | 67 ( 45.9%) | 34 | 23 ( 67.6%) |
| Memory reminder, reader examples | 146 | 90 ( 61.6%) | 34 | 12 ( 35.3%) |
| Memory structured, reader examples | 146 | 98 ( 67.1%) | 34 | 3 (  8.8%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 46 |   0.0 |
| w_remind | 51 |   0.4 |
| w_struct | 49 |  17.3 |
