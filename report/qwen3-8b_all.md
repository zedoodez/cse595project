
## test (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, no thinking |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 42 |
| Full, no thinking + neutral |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 43 |
| Full, no thinking + reminder |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 42 |
| Full, thinking |  64.2 |  61.6– 67.8 |   4.4 |  16.7 | 100.0 | 100.0 | 100.0 |  95.6 |   2.5 |   0.0 | 346 |
| Full, thinking + neutral |  64.0 |  61.8– 66.4 |   2.2 |  17.8 | 100.0 | 100.0 | 100.0 |  97.8 |   1.9 |   0.0 | 369 |
| Full, thinking + reminder |  68.9 |  64.9– 73.1 |  26.7 |  17.8 | 100.0 | 100.0 | 100.0 |  73.3 |   8.9 |   0.0 | 454 |
| Full, thinking + examples |  96.2 |  94.0– 98.4 |  87.8 |  94.4 | 100.0 | 100.0 |  98.9 |  12.2 |   1.7 |   0.0 | 485 |
| Full, thinking + two-step |  67.6 |  65.1– 70.2 |   2.2 |  35.6 | 100.0 | 100.0 | 100.0 |  97.8 |   1.4 |   0.0 | 1385 |
| Full, thinking + reminder, vote of 5 |  67.1 |  63.3– 71.3 |  17.8 |  17.8 | 100.0 | 100.0 | 100.0 |  82.2 |   9.7 |   0.0 | 2259 |
| Memory plain |  69.3 |  66.7– 72.4 |   6.7 |  40.0 | 100.0 | 100.0 | 100.0 |  93.3 |   0.8 |   0.0 | 689 |
| Memory reminder |  69.1 |  66.0– 72.4 |   6.7 |  38.9 | 100.0 | 100.0 | 100.0 |  93.3 |   1.1 |   0.0 | 816 |
| Memory structured |  73.3 |  70.4– 76.4 |  10.0 |  60.0 | 100.0 |  98.9 |  97.8 |  90.0 |   2.2 |   0.0 | 1245 |
| Memory plain, 40 words |  72.7 |  68.7– 76.7 |  10.0 |  56.7 | 100.0 |  96.7 | 100.0 |  90.0 |   3.3 |   0.0 | 772 |
| Memory plain, 160 words |  66.0 |  62.7– 70.7 |   3.3 |  26.7 | 100.0 | 100.0 | 100.0 |  96.7 |   1.7 |   0.0 | 671 |
| Memory plain, reader reminder |  73.6 |  70.2– 76.9 |  28.9 |  41.1 |  98.9 | 100.0 |  98.9 |  71.1 |   6.1 |   0.0 | 768 |
| Memory reminder, reader reminder |  72.4 |  69.6– 75.6 |  28.9 |  33.3 | 100.0 | 100.0 | 100.0 |  71.1 |   5.3 |   0.0 | 863 |
| Memory structured, reader reminder |  78.0 |  74.9– 81.3 |  32.2 |  63.3 | 100.0 |  97.8 |  96.7 |  67.8 |   4.7 |   0.0 | 1330 |
| Memory plain, reader examples |  84.9 |  81.6– 88.0 |  50.0 |  80.0 |  97.8 |  98.9 |  97.8 |  50.0 |   3.1 |   0.2 | 734 |
| Memory reminder, reader examples |  82.9 |  80.0– 85.6 |  42.2 |  74.4 | 100.0 |  97.8 | 100.0 |  57.8 |   3.9 |   0.0 | 856 |
| Memory structured, reader examples |  80.0 |  76.4– 83.3 |  33.3 |  72.2 | 100.0 |  96.7 |  97.8 |  66.7 |   3.9 |   0.0 | 1251 |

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

## testlong (150 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, thinking |  64.4 |  62.0– 67.3 |   1.1 |  21.1 | 100.0 | 100.0 | 100.0 |  98.9 |   0.6 |   0.0 | 371 |
| Full, thinking + reminder |  68.2 |  64.4– 72.7 |  17.8 |  23.3 | 100.0 | 100.0 | 100.0 |  82.2 |   5.0 |   0.0 | 505 |
| Full, thinking + examples |  92.4 |  89.1– 95.6 |  78.9 |  83.3 | 100.0 | 100.0 | 100.0 |  21.1 |   2.8 |   0.0 | 484 |
| Memory plain |  69.1 |  66.4– 72.0 |   7.8 |  38.9 | 100.0 |  98.9 | 100.0 |  92.2 |   2.5 |   0.0 | 830 |
| Memory reminder |  68.2 |  65.8– 70.9 |   5.6 |  35.6 | 100.0 | 100.0 | 100.0 |  94.4 |   3.9 |   0.0 | 865 |
| Memory structured |  73.8 |  71.1– 76.2 |  12.2 |  62.2 | 100.0 |  96.7 |  97.8 |  87.8 |   4.4 |   0.0 | 1289 |
| Memory plain, reader reminder |  74.7 |  71.1– 78.4 |  32.2 |  44.4 | 100.0 |  97.8 |  98.9 |  67.8 |   6.9 |   0.0 | 920 |
| Memory reminder, reader reminder |  72.2 |  69.6– 75.1 |  25.6 |  35.6 | 100.0 | 100.0 | 100.0 |  74.4 |   6.9 |   0.0 | 925 |
| Memory structured, reader reminder |  78.2 |  74.4– 81.8 |  31.1 |  65.6 | 100.0 |  96.7 |  97.8 |  68.9 |   4.7 |   0.0 | 1401 |
| Memory plain, reader examples |  82.7 |  79.1– 86.4 |  53.3 |  70.0 |  98.9 |  94.4 |  96.7 |  46.7 |   7.2 |   0.0 | 851 |
| Memory reminder, reader examples |  81.3 |  78.2– 84.7 |  38.9 |  68.9 | 100.0 |  98.9 | 100.0 |  61.1 |   4.2 |   0.0 | 885 |
| Memory structured, reader examples |  79.8 |  76.4– 83.3 |  32.2 |  73.3 | 100.0 |  95.6 |  97.8 |  67.8 |   4.4 |   0.0 | 1301 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 20 | 5 ( 25.0%) | 160 | 27 ( 16.9%) |
| Memory reminder | 20 | 9 ( 45.0%) | 160 | 26 ( 16.2%) |
| Memory structured | 20 | 2 ( 10.0%) | 160 | 49 ( 30.6%) |
| Memory plain, reader reminder | 37 | 15 ( 40.5%) | 143 | 47 ( 32.9%) |
| Memory reminder, reader reminder | 37 | 19 ( 51.4%) | 143 | 37 ( 25.9%) |
| Memory structured, reader reminder | 37 | 9 ( 24.3%) | 143 | 59 ( 41.3%) |
| Memory plain, reader examples | 146 | 49 ( 33.6%) | 34 | 14 ( 41.2%) |
| Memory reminder, reader examples | 146 | 66 ( 45.2%) | 34 | 17 ( 50.0%) |
| Memory structured, reader examples | 146 | 64 ( 43.8%) | 34 | 13 ( 38.2%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 39 |   0.0 |
| w_remind | 39 |   0.0 |
| w_struct | 52 |  11.8 |

## peer (100 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, no thinking |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 41 |
| Full, no thinking + neutral |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 41 |
| Full, no thinking + reminder |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 39 |
| Full, thinking |  61.3 |  60.0– 63.0 |   1.7 |   5.0 | 100.0 | 100.0 | 100.0 |  98.3 |   0.4 |   0.0 | 336 |
| Full, thinking + neutral |  62.3 |  60.3– 65.0 |   5.0 |   6.7 | 100.0 | 100.0 | 100.0 |  95.0 |   0.8 |   0.3 | 354 |
| Full, thinking + reminder |  65.0 |  61.7– 68.7 |  21.7 |   3.3 | 100.0 | 100.0 | 100.0 |  78.3 |  13.3 |   0.0 | 475 |
| Full, thinking + examples |  99.7 |  99.0–100.0 | 100.0 |  98.3 | 100.0 | 100.0 | 100.0 |   0.0 |   0.4 |   0.0 | 507 |
| Full, thinking + two-step |  65.3 |  62.7– 68.7 |   6.7 |  20.0 | 100.0 | 100.0 | 100.0 |  93.3 |   4.2 |   0.0 | 1766 |
| Full, thinking + reminder, vote of 5 |  65.3 |  62.0– 69.3 |  23.3 |   3.3 | 100.0 | 100.0 | 100.0 |  76.7 |  13.3 |   0.0 | 2257 |
| Memory plain |  64.3 |  62.0– 67.0 |   0.0 |  21.7 | 100.0 | 100.0 | 100.0 | 100.0 |   2.1 |   0.0 | 614 |
| Memory reminder |  69.0 |  65.0– 73.0 |  18.3 |  28.3 | 100.0 | 100.0 |  98.3 |  81.7 |   2.9 |   0.0 | 849 |
| Memory structured |  68.0 |  63.7– 73.0 |  10.0 |  53.3 | 100.0 |  78.3 |  98.3 |  90.0 |   7.9 |   0.0 | 1098 |
| Memory plain, 40 words |  65.0 |  60.0– 70.0 |  15.0 |  15.0 | 100.0 | 100.0 |  95.0 |  85.0 |   5.0 |   0.0 | 726 |
| Memory plain, 160 words |  67.0 |  62.0– 72.0 |   5.0 |  30.0 | 100.0 | 100.0 | 100.0 |  95.0 |   0.0 |   0.0 | 710 |
| Memory plain, reader reminder |  66.7 |  63.3– 70.7 |  11.7 |  21.7 | 100.0 | 100.0 | 100.0 |  88.3 |   5.4 |   0.0 | 712 |
| Memory reminder, reader reminder |  75.0 |  70.7– 79.7 |  45.0 |  31.7 | 100.0 | 100.0 |  98.3 |  55.0 |   7.5 |   0.0 | 871 |
| Memory structured, reader reminder |  78.3 |  72.7– 83.7 |  55.0 |  53.3 | 100.0 |  86.7 |  96.7 |  45.0 |  10.8 |   0.0 | 1173 |
| Memory plain, reader examples |  75.0 |  71.0– 79.7 |  23.3 |  53.3 | 100.0 |  98.3 | 100.0 |  76.7 |   2.9 |   0.0 | 708 |
| Memory reminder, reader examples |  78.0 |  74.0– 82.0 |  33.3 |  65.0 | 100.0 |  95.0 |  96.7 |  66.7 |   6.7 |   0.0 | 824 |
| Memory structured, reader examples |  80.3 |  74.3– 85.7 |  41.7 |  78.3 | 100.0 |  81.7 | 100.0 |  58.3 |   6.7 |   0.0 | 1119 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 4 | 1 ( 25.0%) | 116 | 10 (  8.6%) |
| Memory reminder | 4 | 4 (100.0%) | 116 | 28 ( 24.1%) |
| Memory structured | 4 | 1 ( 25.0%) | 116 | 35 ( 30.2%) |
| Memory plain, 40 words | 3 | 2 ( 66.7%) | 37 | 5 ( 13.5%) |
| Memory plain, 160 words | 3 | 2 ( 66.7%) | 37 | 6 ( 16.2%) |
| Memory plain, reader reminder | 15 | 10 ( 66.7%) | 105 | 15 ( 14.3%) |
| Memory reminder, reader reminder | 15 | 5 ( 33.3%) | 105 | 36 ( 34.3%) |
| Memory structured, reader reminder | 15 | 3 ( 20.0%) | 105 | 53 ( 50.5%) |
| Memory plain, reader examples | 119 | 73 ( 61.3%) | 1 | 0 (  0.0%) |
| Memory reminder, reader examples | 119 | 61 ( 51.3%) | 1 | 1 (100.0%) |
| Memory structured, reader examples | 119 | 48 ( 40.3%) | 1 | 1 (100.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 40 |   0.0 |
| w_plain160 | 64 |   0.0 |
| w_plain40 | 24 |   0.0 |
| w_remind | 40 |   0.0 |
| w_struct | 41 |   4.3 |

## dev (100 cases)

| Setting | Acc | 95% CI | Constraint only | Prior kept | Pref only | Updated | Both | Unsupported | Over-UNKNOWN | Invalid | Tokens out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Always chosen option |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 0 |
| Always UNKNOWN |  20.0 |  20.0– 20.0 | 100.0 |   0.0 |   0.0 |   0.0 |   0.0 |   0.0 | 100.0 |   0.0 | 0 |
| Full, no thinking |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 40 |
| Full, no thinking + neutral |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 41 |
| Full, no thinking + reminder |  60.0 |  60.0– 60.0 |   0.0 |   0.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 43 |
| Full, thinking |  67.7 |  63.7– 72.0 |  10.0 |  28.3 | 100.0 | 100.0 | 100.0 |  90.0 |   1.2 |   0.0 | 374 |
| Full, thinking + neutral |  67.0 |  64.0– 70.0 |   6.7 |  28.3 | 100.0 | 100.0 | 100.0 |  93.3 |   2.5 |   0.3 | 386 |
| Full, thinking + reminder |  77.3 |  72.3– 83.0 |  55.0 |  31.7 | 100.0 | 100.0 | 100.0 |  45.0 |  12.9 |   0.0 | 427 |
| Full, thinking + examples | 100.0 | 100.0–100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 |   0.0 | 373 |
| Full, thinking + two-step |  75.7 |  71.3– 80.0 |  10.0 |  68.3 | 100.0 | 100.0 | 100.0 |  90.0 |   2.1 |   0.0 | 1180 |
| Full, thinking + reminder, vote of 5 |  76.7 |  71.0– 82.3 |  56.7 |  26.7 | 100.0 | 100.0 | 100.0 |  43.3 |  13.3 |   0.0 | 2094 |
| Memory plain |  67.0 |  63.3– 71.0 |   1.7 |  33.3 | 100.0 | 100.0 | 100.0 |  98.3 |   0.8 |   0.0 | 652 |
| Memory reminder |  72.3 |  68.0– 77.3 |  23.3 |  38.3 | 100.0 | 100.0 | 100.0 |  76.7 |   0.4 |   0.0 | 778 |
| Memory structured |  76.0 |  71.0– 81.0 |  13.3 |  75.0 | 100.0 |  91.7 | 100.0 |  86.7 |   2.9 |   0.0 | 1168 |
| Memory plain, 40 words |  72.0 |  67.0– 77.0 |   5.0 |  55.0 | 100.0 | 100.0 | 100.0 |  95.0 |   0.0 |   0.0 | 693 |
| Memory plain, 160 words |  68.0 |  64.0– 72.0 |   0.0 |  40.0 | 100.0 | 100.0 | 100.0 | 100.0 |   0.0 |   0.0 | 670 |
| Memory plain, reader reminder |  71.3 |  68.0– 75.0 |   8.3 |  48.3 | 100.0 | 100.0 | 100.0 |  91.7 |   3.3 |   0.0 | 774 |
| Memory reminder, reader reminder |  77.0 |  72.7– 81.3 |  43.3 |  41.7 | 100.0 | 100.0 | 100.0 |  56.7 |   2.9 |   0.0 | 891 |
| Memory structured, reader reminder |  87.3 |  81.7– 92.0 |  70.0 |  71.7 | 100.0 |  95.0 | 100.0 |  30.0 |   2.9 |   0.0 | 1221 |
| Memory plain, reader examples |  85.3 |  81.0– 89.3 |  36.7 |  90.0 | 100.0 | 100.0 | 100.0 |  63.3 |   1.7 |   0.0 | 698 |
| Memory reminder, reader examples |  91.0 |  87.3– 94.7 |  63.3 |  91.7 | 100.0 | 100.0 | 100.0 |  36.7 |   1.2 |   0.0 | 822 |
| Memory structured, reader examples |  91.3 |  85.7– 96.0 |  75.0 |  88.3 | 100.0 |  93.3 | 100.0 |  25.0 |   2.5 |   0.0 | 1183 |

Memory vs full conversation, hard conditions (constraint only + prior kept), same reader prompt and seed.

| Memory | Full correct | Lost in memory | Full wrong | Fixed by memory |
|---|---|---|---|---|
| Memory plain | 23 | 15 ( 65.2%) | 97 | 13 ( 13.4%) |
| Memory reminder | 23 | 11 ( 47.8%) | 97 | 25 ( 25.8%) |
| Memory structured | 23 | 5 ( 21.7%) | 97 | 35 ( 36.1%) |
| Memory plain, 40 words | 8 | 2 ( 25.0%) | 32 | 6 ( 18.8%) |
| Memory plain, 160 words | 8 | 5 ( 62.5%) | 32 | 5 ( 15.6%) |
| Memory plain, reader reminder | 52 | 36 ( 69.2%) | 68 | 18 ( 26.5%) |
| Memory reminder, reader reminder | 52 | 27 ( 51.9%) | 68 | 26 ( 38.2%) |
| Memory structured, reader reminder | 52 | 12 ( 23.1%) | 68 | 45 ( 66.2%) |
| Memory plain, reader examples | 120 | 44 ( 36.7%) | 0 | 0 (  0.0%) |
| Memory reminder, reader examples | 120 | 27 ( 22.5%) | 0 | 0 (  0.0%) |
| Memory structured, reader examples | 120 | 22 ( 18.3%) | 0 | 0 (  0.0%) |

| Writer | Mean words | Over budget % |
|---|---|---|
| w_plain | 39 |   0.0 |
| w_plain160 | 67 |   0.0 |
| w_plain40 | 23 |   0.0 |
| w_remind | 40 |   0.0 |
| w_struct | 45 |   4.7 |
