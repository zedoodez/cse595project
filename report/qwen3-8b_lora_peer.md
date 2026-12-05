
## peer (100 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  61.3 |  60.0– 63.0 |   1.7 |   5.0 | 100.0 | 100.0 | 100.0 |  98.3 |   0.4 |   0.0 | 336 |
| Full, thinking + reminder |  65.0 |  62.0– 68.7 |  21.7 |   3.3 | 100.0 | 100.0 | 100.0 |  78.3 |  13.3 |   0.0 | 475 |
| Full, thinking + examples |  99.7 |  99.0–100.0 | 100.0 |  98.3 | 100.0 | 100.0 | 100.0 |   0.0 |   0.4 |   0.0 | 507 |
| Memory plain |  95.0 |  92.3– 97.7 |  91.7 |  83.3 | 100.0 | 100.0 | 100.0 |   8.3 |   3.3 |   0.0 | 365 |
| Memory reminder |  89.7 |  85.0– 93.7 |  86.7 |  85.0 | 100.0 |  78.3 |  98.3 |  13.3 |   4.6 |   0.0 | 381 |
| Memory structured |  90.3 |  86.0– 94.7 |  91.7 |  81.7 |  98.3 |  81.7 |  98.3 |   8.3 |   4.6 |   0.0 | 386 |
| Memory plain, reader reminder |  95.0 |  92.0– 97.7 |  91.7 |  83.3 | 100.0 | 100.0 | 100.0 |   8.3 |   4.2 |   0.0 | 385 |
| Memory reminder, reader reminder |  88.7 |  84.3– 92.7 |  88.3 |  78.3 | 100.0 |  78.3 |  98.3 |  11.7 |   6.2 |   0.0 | 409 |
| Memory structured, reader reminder |  90.0 |  86.0– 93.7 |  93.3 |  75.0 |  98.3 |  83.3 | 100.0 |   6.7 |   5.8 |   0.0 | 424 |
| Memory plain, reader examples |  97.0 |  94.3– 99.0 |  93.3 |  91.7 | 100.0 | 100.0 | 100.0 |   6.7 |   2.1 |   0.0 | 342 |
| Memory reminder, reader examples |  91.3 |  87.0– 95.0 |  90.0 |  90.0 | 100.0 |  78.3 |  98.3 |  10.0 |   3.3 |   0.0 | 402 |
| Memory structured, reader examples |  92.0 |  88.0– 95.3 |  95.0 |  81.7 |  98.3 |  85.0 | 100.0 |   5.0 |   4.2 |   0.0 | 373 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 4 | 0 (  0.0%) | 116 | 101 ( 87.1%) |
| Memory reminder | 4 | 0 (  0.0%) | 116 | 99 ( 85.3%) |
| Memory structured | 4 | 0 (  0.0%) | 116 | 100 ( 86.2%) |
| Memory plain, reader reminder | 15 | 1 (  6.7%) | 105 | 91 ( 86.7%) |
| Memory reminder, reader reminder | 15 | 3 ( 20.0%) | 105 | 88 ( 83.8%) |
| Memory structured, reader reminder | 15 | 1 (  6.7%) | 105 | 87 ( 82.9%) |
| Memory plain, reader examples | 119 | 9 (  7.6%) | 1 | 1 (100.0%) |
| Memory reminder, reader examples | 119 | 12 ( 10.1%) | 1 | 1 (100.0%) |
| Memory structured, reader examples | 119 | 14 ( 11.8%) | 1 | 1 (100.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 42 |   0.0 |
| w_remind | 44 |   0.0 |
| w_struct | 45 |   0.0 |
