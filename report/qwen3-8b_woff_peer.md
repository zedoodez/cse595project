
## peer (100 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  61.3 |  60.0– 63.0 |   1.7 |   5.0 | 100.0 | 100.0 | 100.0 |  98.3 |   0.4 |   0.0 | 336 |
| Full, thinking + reminder |  65.0 |  62.0– 68.7 |  21.7 |   3.3 | 100.0 | 100.0 | 100.0 |  78.3 |  13.3 |   0.0 | 475 |
| Full, thinking + examples |  99.7 |  99.0–100.0 | 100.0 |  98.3 | 100.0 | 100.0 | 100.0 |   0.0 |   0.4 |   0.0 | 507 |
| Memory plain |  61.7 |  60.3– 63.3 |   5.0 |   3.3 | 100.0 | 100.0 | 100.0 |  95.0 |   0.4 |   0.0 | 363 |
| Memory reminder |  63.0 |  61.0– 65.3 |   3.3 |  11.7 | 100.0 | 100.0 | 100.0 |  96.7 |   2.5 |   0.0 | 390 |
| Memory structured |  63.3 |  61.3– 66.0 |   6.7 |  10.0 | 100.0 | 100.0 | 100.0 |  93.3 |   4.6 |   0.0 | 367 |
| Memory plain, reader reminder |  61.3 |  60.3– 62.7 |   5.0 |   1.7 | 100.0 | 100.0 | 100.0 |  95.0 |   2.5 |   0.0 | 484 |
| Memory reminder, reader reminder |  64.0 |  62.3– 66.0 |  11.7 |   8.3 | 100.0 | 100.0 | 100.0 |  88.3 |   8.3 |   0.0 | 484 |
| Memory structured, reader reminder |  68.7 |  64.7– 72.7 |  35.0 |   8.3 | 100.0 | 100.0 | 100.0 |  65.0 |  16.7 |   0.0 | 504 |
| Memory plain, reader examples |  63.0 |  61.0– 65.7 |   6.7 |  10.0 | 100.0 |  98.3 | 100.0 |  93.3 |   2.5 |   0.0 | 441 |
| Memory reminder, reader examples |  67.3 |  64.3– 70.7 |  11.7 |  25.0 | 100.0 | 100.0 | 100.0 |  88.3 |   2.5 |   0.0 | 474 |
| Memory structured, reader examples |  68.7 |  65.0– 73.0 |  18.3 |  25.0 | 100.0 | 100.0 | 100.0 |  81.7 |   3.8 |   0.0 | 564 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 4 | 4 (100.0%) | 116 | 5 (  4.3%) |
| Memory reminder | 4 | 4 (100.0%) | 116 | 9 (  7.8%) |
| Memory structured | 4 | 4 (100.0%) | 116 | 10 (  8.6%) |
| Memory plain, reader reminder | 15 | 14 ( 93.3%) | 105 | 3 (  2.9%) |
| Memory reminder, reader reminder | 15 | 12 ( 80.0%) | 105 | 9 (  8.6%) |
| Memory structured, reader reminder | 15 | 8 ( 53.3%) | 105 | 19 ( 18.1%) |
| Memory plain, reader examples | 119 | 109 ( 91.6%) | 1 | 0 (  0.0%) |
| Memory reminder, reader examples | 119 | 97 ( 81.5%) | 1 | 0 (  0.0%) |
| Memory structured, reader examples | 119 | 93 ( 78.2%) | 1 | 0 (  0.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 48 |   3.0 |
| w_remind | 40 |   0.3 |
| w_struct | 32 |   1.7 |
