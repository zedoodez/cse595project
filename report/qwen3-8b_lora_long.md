
## testlong (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  64.4 |  62.0– 67.3 |   1.1 |  21.1 | 100.0 | 100.0 | 100.0 |  98.9 |   0.6 |   0.0 | 371 |
| Full, thinking + reminder |  68.2 |  64.7– 72.4 |  17.8 |  23.3 | 100.0 | 100.0 | 100.0 |  82.2 |   5.0 |   0.0 | 505 |
| Full, thinking + examples |  92.4 |  89.1– 95.6 |  78.9 |  83.3 | 100.0 | 100.0 | 100.0 |  21.1 |   2.8 |   0.0 | 484 |
| Memory plain |  94.9 |  92.4– 97.1 |  95.6 |  78.9 | 100.0 | 100.0 | 100.0 |   4.4 |   5.3 |   0.0 | 329 |
| Memory reminder |  93.6 |  90.2– 96.7 |  97.8 |  74.4 | 100.0 |  97.8 |  97.8 |   2.2 |   7.2 |   0.0 | 325 |
| Memory structured |  91.6 |  89.1– 93.8 | 100.0 |  65.6 |  98.9 |  95.6 |  97.8 |   0.0 |  10.3 |   0.0 | 331 |
| Memory plain, reader reminder |  94.0 |  91.3– 96.4 |  95.6 |  75.6 | 100.0 | 100.0 |  98.9 |   4.4 |   6.1 |   0.0 | 355 |
| Memory reminder, reader reminder |  93.1 |  90.0– 96.0 |  97.8 |  75.6 |  98.9 |  96.7 |  96.7 |   2.2 |   7.8 |   0.0 | 353 |
| Memory structured, reader reminder |  91.1 |  88.4– 93.8 |  97.8 |  66.7 |  98.9 |  95.6 |  96.7 |   2.2 |  10.6 |   0.0 | 367 |
| Memory plain, reader examples |  94.7 |  92.2– 96.9 |  95.6 |  81.1 |  98.9 |  98.9 |  98.9 |   4.4 |   5.3 |   0.0 | 331 |
| Memory reminder, reader examples |  94.7 |  91.6– 97.6 |  97.8 |  80.0 | 100.0 |  97.8 |  97.8 |   2.2 |   5.6 |   0.0 | 328 |
| Memory structured, reader examples |  92.4 |  90.0– 94.9 | 100.0 |  70.0 |  98.9 |  95.6 |  97.8 |   0.0 |   8.9 |   0.0 | 341 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 20 | 3 ( 15.0%) | 160 | 140 ( 87.5%) |
| Memory reminder | 20 | 4 ( 20.0%) | 160 | 139 ( 86.9%) |
| Memory structured | 20 | 5 ( 25.0%) | 160 | 134 ( 83.8%) |
| Memory plain, reader reminder | 37 | 3 (  8.1%) | 143 | 120 ( 83.9%) |
| Memory reminder, reader reminder | 37 | 2 (  5.4%) | 143 | 121 ( 84.6%) |
| Memory structured, reader reminder | 37 | 5 ( 13.5%) | 143 | 116 ( 81.1%) |
| Memory plain, reader examples | 146 | 16 ( 11.0%) | 34 | 29 ( 85.3%) |
| Memory reminder, reader examples | 146 | 14 (  9.6%) | 34 | 28 ( 82.4%) |
| Memory structured, reader examples | 146 | 20 ( 13.7%) | 34 | 27 ( 79.4%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 43 |   0.0 |
| w_remind | 44 |   0.2 |
| w_struct | 46 |   0.0 |
