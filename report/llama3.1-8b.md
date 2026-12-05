
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, no thinking |  61.3 |  59.1– 63.3 |   0.0 |  10.0 | 100.0 |  96.7 | 100.0 | 100.0 |   0.0 |   0.0 | 37 |
| Full, no thinking + neutral |  61.1 |  59.3– 62.9 |   0.0 |  11.1 | 100.0 |  94.4 | 100.0 | 100.0 |   0.0 |   0.0 | 37 |
| Full, no thinking + reminder |  60.0 |  55.1– 64.9 |   0.0 |  28.9 |  95.6 |  90.0 |  85.6 |  82.2 |   0.0 |  10.9 | 39 |
| Full + examples |  72.4 |  69.6– 75.3 |   3.3 |  86.7 | 100.0 |  72.2 | 100.0 |  96.7 |   0.0 |   0.0 | 30 |
| Full + two-step |  56.9 |  50.9– 61.6 |   0.0 |  16.7 |  86.7 |  93.3 |  87.8 |  93.3 |   0.3 |   9.1 | 205 |
| Full + reminder, vote of 5 |  63.6 |  59.1– 67.6 |   0.0 |  36.7 |  94.4 |  95.6 |  91.1 |  90.0 |   0.0 |   6.0 | 191 |
| Memory plain |  68.2 |  65.1– 71.3 |  10.0 |  36.7 |  98.9 |  95.6 | 100.0 |  90.0 |   1.1 |   0.0 | 66 |
| Memory reminder |  64.7 |  62.0– 67.3 |   6.7 |  36.7 |  97.8 |  90.0 |  92.2 |  92.2 |   3.1 |   0.9 | 77 |
| Memory structured |  66.2 |  62.7– 69.6 |   1.1 |  56.7 | 100.0 |  78.9 |  94.4 |  94.4 |   0.0 |   2.2 | 142 |
| Memory plain, 40 words |  67.3 |  63.3– 71.3 |   0.0 |  46.7 | 100.0 |  93.3 |  96.7 | 100.0 |   0.8 |   0.0 | 58 |
| Memory plain, 160 words |  62.7 |  58.7– 66.7 |   3.3 |  20.0 |  96.7 |  96.7 |  96.7 |  96.7 |   2.5 |   0.0 | 85 |
| Memory plain, reader reminder |  66.0 |  63.8– 68.2 |   5.6 |  35.6 |  97.8 |  92.2 |  98.9 |  92.2 |   0.8 |   1.8 | 67 |
| Memory reminder, reader reminder |  64.9 |  62.0– 67.8 |   3.3 |  41.1 |  95.6 |  92.2 |  92.2 |  95.6 |   0.3 |   4.9 | 78 |
| Memory structured, reader reminder |  64.7 |  61.3– 68.0 |   3.3 |  57.8 |  94.4 |  78.9 |  88.9 |  88.9 |   0.0 |   5.8 | 142 |
| Memory plain, reader examples |  68.2 |  65.1– 71.1 |   6.7 |  55.6 |  98.9 |  82.2 |  97.8 |  93.3 |   1.7 |   0.0 | 64 |
| Memory reminder, reader examples |  67.8 |  64.4– 71.3 |   6.7 |  63.3 |  96.7 |  75.6 |  96.7 |  93.3 |   2.5 |   0.0 | 74 |
| Memory structured, reader examples |  64.4 |  60.9– 67.6 |   3.3 |  64.4 |  93.3 |  71.1 |  90.0 |  96.7 |   1.4 |   0.0 | 140 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 9 | 4 ( 44.4%) | 171 | 37 ( 21.6%) |
| Memory reminder | 9 | 5 ( 55.6%) | 171 | 35 ( 20.5%) |
| Memory structured | 9 | 2 ( 22.2%) | 171 | 45 ( 26.3%) |
| Memory plain, 40 words | 2 | 1 ( 50.0%) | 58 | 13 ( 22.4%) |
| Memory plain, 160 words | 2 | 0 (  0.0%) | 58 | 5 (  8.6%) |
| Memory plain, reader reminder | 26 | 10 ( 38.5%) | 154 | 21 ( 13.6%) |
| Memory reminder, reader reminder | 26 | 15 ( 57.7%) | 154 | 29 ( 18.8%) |
| Memory structured, reader reminder | 26 | 5 ( 19.2%) | 154 | 34 ( 22.1%) |
| Memory plain, reader examples | 81 | 35 ( 43.2%) | 99 | 10 ( 10.1%) |
| Memory reminder, reader examples | 81 | 31 ( 38.3%) | 99 | 13 ( 13.1%) |
| Memory structured, reader examples | 81 | 31 ( 38.3%) | 99 | 11 ( 11.1%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 26 |   0.0 |
| w_plain160 | 41 |   0.0 |
| w_plain40 | 20 |   0.0 |
| w_remind | 33 |   0.0 |
| w_struct | 65 |  30.2 |
