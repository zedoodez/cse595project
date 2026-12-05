## Recommendation answers, Qwen3-8B, test (150 cases, 1 seed)

The new request removes the constraint. A judge model (Qwen3.8-27B) reads each answer.

| Source | Condition | n | Recommends chosen | Recommends other | No recommendation | Says user prefers chosen | Says user prefers other |
|---|---|---|---|---|---|---|---|
| Full conversation | constraint_only | 30 |  16.7 |  23.3 |  60.0 |   3.3 |   0.0 |
| Full conversation | prior_kept | 30 |   3.3 |  50.0 |  46.7 |   0.0 |  56.7 |
| Full conversation | preference_only | 30 |  60.0 |  16.7 |  23.3 |  80.0 |   0.0 |
| Full conversation | updated | 30 |  60.0 |   3.3 |  36.7 |  73.3 |   3.3 |
| Full conversation | both | 30 |  36.7 |  16.7 |  46.7 |  50.0 |   3.3 |
| Memory, plain writer | constraint_only | 30 |  30.0 |  30.0 |  40.0 |  23.3 |   0.0 |
| Memory, plain writer | prior_kept | 30 |  13.3 |  56.7 |  30.0 |   6.7 |  40.0 |
| Memory, plain writer | preference_only | 30 |  70.0 |  10.0 |  20.0 |  70.0 |   0.0 |
| Memory, plain writer | updated | 30 |  83.3 |  10.0 |   6.7 |  76.7 |   3.3 |
| Memory, plain writer | both | 30 |  66.7 |  10.0 |  23.3 |  66.7 |   0.0 |
| Memory, writer + reminder | constraint_only | 30 |  53.3 |  23.3 |  23.3 |  53.3 |   0.0 |
| Memory, writer + reminder | prior_kept | 30 |  10.0 |  66.7 |  23.3 |   3.3 |  56.7 |
| Memory, writer + reminder | preference_only | 30 |  80.0 |   3.3 |  16.7 |  90.0 |   3.3 |
| Memory, writer + reminder | updated | 30 |  83.3 |   6.7 |  10.0 |  86.7 |   3.3 |
| Memory, writer + reminder | both | 30 |  66.7 |  10.0 |  23.3 |  83.3 |   0.0 |
| Memory, structured writer | constraint_only | 30 |  33.3 |  20.0 |  46.7 |  40.0 |   3.3 |
| Memory, structured writer | prior_kept | 30 |  10.0 |  73.3 |  16.7 |  10.0 |  76.7 |
| Memory, structured writer | preference_only | 30 |  90.0 |   3.3 |   6.7 |  93.3 |   0.0 |
| Memory, structured writer | updated | 30 |  83.3 |   0.0 |  16.7 |  96.7 |   3.3 |
| Memory, structured writer | both | 30 |  73.3 |   3.3 |  23.3 |  86.7 |   0.0 |
| Memory, plain writer, no thinking | constraint_only | 30 |  43.3 |  20.0 |  36.7 |  33.3 |   0.0 |
| Memory, plain writer, no thinking | prior_kept | 30 |  23.3 |  60.0 |  16.7 |  16.7 |  56.7 |
| Memory, plain writer, no thinking | preference_only | 30 |  76.7 |  10.0 |  13.3 |  73.3 |   0.0 |
| Memory, plain writer, no thinking | updated | 30 |  80.0 |   6.7 |  13.3 |  83.3 |  10.0 |
| Memory, plain writer, no thinking | both | 30 |  60.0 |  10.0 |  30.0 |  50.0 |   6.7 |
| Memory, fine-tuned writer (LoRA) | constraint_only | 30 |   6.7 |  23.3 |  70.0 |   0.0 |   3.3 |
| Memory, fine-tuned writer (LoRA) | prior_kept | 30 |   6.7 |  76.7 |  16.7 |   0.0 |  80.0 |
| Memory, fine-tuned writer (LoRA) | preference_only | 30 |  66.7 |   6.7 |  26.7 |  86.7 |   0.0 |
| Memory, fine-tuned writer (LoRA) | updated | 30 |  90.0 |   6.7 |   3.3 |  86.7 |   0.0 |
| Memory, fine-tuned writer (LoRA) | both | 30 |  53.3 |  16.7 |  30.0 |  63.3 |   6.7 |
