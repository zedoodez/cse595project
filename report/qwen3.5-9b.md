
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  78.0 |  75.3– 80.7 |   6.7 |  83.3 | 100.0 | 100.0 | 100.0 |  92.2 |   0.3 |   2.0 | 1906 |
| Full, thinking + reminder |  99.1 |  98.2– 99.8 |  97.8 |  97.8 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 |   0.9 | 2144 |
| Full, thinking + examples | 100.0 | 100.0–100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 |   0.0 | 1988 |
| Memory plain |  77.8 |  74.9– 80.9 |  17.8 |  77.8 | 100.0 |  96.7 |  96.7 |  78.9 |   3.1 |   2.0 | 5781 |
| Memory reminder |  85.3 |  82.0– 88.7 |  41.1 |  92.2 |  97.8 |  97.8 |  97.8 |  56.7 |   1.1 |   1.3 | 5958 |
| Memory structured |  80.7 |  76.7– 84.2 |  57.8 |  74.4 |  91.1 |  93.3 |  86.7 |  38.9 |   9.2 |   3.3 | 8149 |
| Memory plain, reader reminder |  88.0 |  84.9– 90.9 |  65.6 |  85.6 | 100.0 |  97.8 |  91.1 |  28.9 |   3.6 |   2.4 | 6303 |
| Memory reminder, reader reminder |  93.6 |  91.6– 95.6 |  84.4 |  93.3 |  95.6 |  98.9 |  95.6 |  13.3 |   2.5 |   1.6 | 6172 |
| Memory structured, reader reminder |  85.6 |  82.2– 88.7 |  92.2 |  73.3 |  92.2 |  92.2 |  77.8 |   4.4 |  12.8 |   3.3 | 8570 |
| Memory plain, reader examples |  87.6 |  84.4– 90.7 |  58.9 |  87.8 | 100.0 |  98.9 |  92.2 |  38.9 |   3.6 |   1.1 | 6327 |
| Memory reminder, reader examples |  94.0 |  91.1– 96.4 |  84.4 |  91.1 |  97.8 |  97.8 |  98.9 |  15.6 |   1.7 |   1.3 | 6325 |
| Memory structured, reader examples |  90.7 |  87.1– 93.8 |  92.2 |  85.6 |  93.3 |  95.6 |  86.7 |   6.7 |   8.9 |   0.9 | 8775 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 81 | 16 ( 19.8%) | 99 | 21 ( 21.2%) |
| Memory reminder | 81 | 9 ( 11.1%) | 99 | 48 ( 48.5%) |
| Memory structured | 81 | 18 ( 22.2%) | 99 | 56 ( 56.6%) |
| Memory plain, reader reminder | 176 | 43 ( 24.4%) | 4 | 3 ( 75.0%) |
| Memory reminder, reader reminder | 176 | 19 ( 10.8%) | 4 | 3 ( 75.0%) |
| Memory structured, reader reminder | 176 | 31 ( 17.6%) | 4 | 4 (100.0%) |
| Memory plain, reader examples | 180 | 48 ( 26.7%) | 0 | 0 (  0.0%) |
| Memory reminder, reader examples | 180 | 22 ( 12.2%) | 0 | 0 (  0.0%) |
| Memory structured, reader examples | 180 | 20 ( 11.1%) | 0 | 0 (  0.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 42 |   0.0 |
| w_remind | 37 |   0.0 |
| w_struct | 40 |   0.0 |
