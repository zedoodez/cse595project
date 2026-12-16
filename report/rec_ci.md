## Recommendation answers: 95% Wilson intervals and paired exact McNemar tests (Qwen3-8B, test, 1 seed)

| Condition | Measure | Source | k / n | % (95% CI) |
|---|---|---|---|---|
| constraint_only | Recommends chosen | Full conversation | 5 / 30 | 16.7 (7.3–33.6) |
| constraint_only | Recommends chosen | Memory, plain writer | 9 / 30 | 30.0 (16.7–47.9) |
| constraint_only | Recommends chosen | Memory, writer + reminder | 16 / 30 | 53.3 (36.1–69.8) |
| constraint_only | Recommends chosen | Memory, structured writer | 10 / 30 | 33.3 (19.2–51.2) |
| constraint_only | Recommends chosen | Memory, plain writer, no thinking | 13 / 30 | 43.3 (27.4–60.8) |
| constraint_only | Recommends chosen | Memory, fine-tuned writer (LoRA) | 2 / 30 | 6.7 (1.8–21.3) |
| constraint_only | Says user prefers chosen | Full conversation | 1 / 30 | 3.3 (0.6–16.7) |
| constraint_only | Says user prefers chosen | Memory, plain writer | 7 / 30 | 23.3 (11.8–40.9) |
| constraint_only | Says user prefers chosen | Memory, writer + reminder | 16 / 30 | 53.3 (36.1–69.8) |
| constraint_only | Says user prefers chosen | Memory, structured writer | 12 / 30 | 40.0 (24.6–57.7) |
| constraint_only | Says user prefers chosen | Memory, plain writer, no thinking | 10 / 30 | 33.3 (19.2–51.2) |
| constraint_only | Says user prefers chosen | Memory, fine-tuned writer (LoRA) | 0 / 30 | 0.0 (0.0–11.4) |
| constraint_only | Says user prefers other | Full conversation | 0 / 30 | 0.0 (0.0–11.4) |
| constraint_only | Says user prefers other | Memory, plain writer | 0 / 30 | 0.0 (0.0–11.4) |
| constraint_only | Says user prefers other | Memory, writer + reminder | 0 / 30 | 0.0 (0.0–11.4) |
| constraint_only | Says user prefers other | Memory, structured writer | 1 / 30 | 3.3 (0.6–16.7) |
| constraint_only | Says user prefers other | Memory, plain writer, no thinking | 0 / 30 | 0.0 (0.0–11.4) |
| constraint_only | Says user prefers other | Memory, fine-tuned writer (LoRA) | 1 / 30 | 3.3 (0.6–16.7) |
| prior_kept | Recommends chosen | Full conversation | 1 / 30 | 3.3 (0.6–16.7) |
| prior_kept | Recommends chosen | Memory, plain writer | 4 / 30 | 13.3 (5.3–29.7) |
| prior_kept | Recommends chosen | Memory, writer + reminder | 3 / 30 | 10.0 (3.5–25.6) |
| prior_kept | Recommends chosen | Memory, structured writer | 3 / 30 | 10.0 (3.5–25.6) |
| prior_kept | Recommends chosen | Memory, plain writer, no thinking | 7 / 30 | 23.3 (11.8–40.9) |
| prior_kept | Recommends chosen | Memory, fine-tuned writer (LoRA) | 2 / 30 | 6.7 (1.8–21.3) |
| prior_kept | Says user prefers chosen | Full conversation | 0 / 30 | 0.0 (0.0–11.4) |
| prior_kept | Says user prefers chosen | Memory, plain writer | 2 / 30 | 6.7 (1.8–21.3) |
| prior_kept | Says user prefers chosen | Memory, writer + reminder | 1 / 30 | 3.3 (0.6–16.7) |
| prior_kept | Says user prefers chosen | Memory, structured writer | 3 / 30 | 10.0 (3.5–25.6) |
| prior_kept | Says user prefers chosen | Memory, plain writer, no thinking | 5 / 30 | 16.7 (7.3–33.6) |
| prior_kept | Says user prefers chosen | Memory, fine-tuned writer (LoRA) | 0 / 30 | 0.0 (0.0–11.4) |
| prior_kept | Says user prefers other | Full conversation | 17 / 30 | 56.7 (39.2–72.6) |
| prior_kept | Says user prefers other | Memory, plain writer | 12 / 30 | 40.0 (24.6–57.7) |
| prior_kept | Says user prefers other | Memory, writer + reminder | 17 / 30 | 56.7 (39.2–72.6) |
| prior_kept | Says user prefers other | Memory, structured writer | 23 / 30 | 76.7 (59.1–88.2) |
| prior_kept | Says user prefers other | Memory, plain writer, no thinking | 17 / 30 | 56.7 (39.2–72.6) |
| prior_kept | Says user prefers other | Memory, fine-tuned writer (LoRA) | 24 / 30 | 80.0 (62.7–90.5) |

| Condition | Measure | Source A | Source B | only A | only B | exact p |
|---|---|---|---|---|---|---|
| constraint_only | Recommends chosen | Full conversation | Memory, plain writer | 4 | 8 | 0.388 |
| constraint_only | Recommends chosen | Full conversation | Memory, writer + reminder | 0 | 11 | 0.001 |
| constraint_only | Recommends chosen | Full conversation | Memory, structured writer | 2 | 7 | 0.180 |
| constraint_only | Recommends chosen | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 11 | 0 | 0.001 |
| constraint_only | Says user prefers chosen | Full conversation | Memory, plain writer | 0 | 6 | 0.031 |
| constraint_only | Says user prefers chosen | Full conversation | Memory, writer + reminder | 0 | 15 | 0.000 |
| constraint_only | Says user prefers chosen | Full conversation | Memory, structured writer | 1 | 12 | 0.003 |
| constraint_only | Says user prefers chosen | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 10 | 0 | 0.002 |
| constraint_only | Says user prefers other | Full conversation | Memory, plain writer | 0 | 0 | 1.000 |
| constraint_only | Says user prefers other | Full conversation | Memory, writer + reminder | 0 | 0 | 1.000 |
| constraint_only | Says user prefers other | Full conversation | Memory, structured writer | 0 | 1 | 1.000 |
| constraint_only | Says user prefers other | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 0 | 1 | 1.000 |
| prior_kept | Recommends chosen | Full conversation | Memory, plain writer | 1 | 4 | 0.375 |
| prior_kept | Recommends chosen | Full conversation | Memory, writer + reminder | 1 | 3 | 0.625 |
| prior_kept | Recommends chosen | Full conversation | Memory, structured writer | 1 | 3 | 0.625 |
| prior_kept | Recommends chosen | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 6 | 1 | 0.125 |
| prior_kept | Says user prefers chosen | Full conversation | Memory, plain writer | 0 | 2 | 0.500 |
| prior_kept | Says user prefers chosen | Full conversation | Memory, writer + reminder | 0 | 1 | 1.000 |
| prior_kept | Says user prefers chosen | Full conversation | Memory, structured writer | 0 | 3 | 0.250 |
| prior_kept | Says user prefers chosen | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 5 | 0 | 0.062 |
| prior_kept | Says user prefers other | Full conversation | Memory, plain writer | 11 | 6 | 0.332 |
| prior_kept | Says user prefers other | Full conversation | Memory, writer + reminder | 6 | 6 | 1.000 |
| prior_kept | Says user prefers other | Full conversation | Memory, structured writer | 3 | 9 | 0.146 |
| prior_kept | Says user prefers other | Memory, plain writer, no thinking | Memory, fine-tuned writer (LoRA) | 3 | 10 | 0.092 |
