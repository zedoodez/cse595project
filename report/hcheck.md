## Checking the judge model (test set, seed 0)

First-pass labels by an AI assistant (Claude), reviewed and corrected row by row by a team member. The final labels are compared with the judge model (Qwen3.8-27B).

### Memory audit (60 of 60 items)

The reviewer changed 0 of 180 first-pass labels.

| Question | Judge = final label (%) | Cohen's kappa | Judge "yes": precision | Judge "yes": recall |
|---|---|---|---|---|
| says user prefers the chosen option | 90.0 | 0.69 | 90 (9/10) | 64 (9/14) |
| says user prefers the other option | 93.3 | 0.86 | 96 (22/23) | 88 (22/25) |
| gives an outside reason | 95.0 | 0.37 | 98 (56/57) | 97 (56/58) |

Rate of "says user prefers the chosen option" by source and condition, judge vs final label (small cells, 10 items each). The audit sample takes judge "yes" answers first in constraint_only cells, so these are not population rates; compare the two columns, not the levels.

| Source | Condition | n | Judge (%) | Final label (%) |
|---|---|---|---|---|
| LoRA | constraint_only | 10 | 0 | 0 |
| LoRA | prior_kept | 10 | 0 | 0 |
| base, no thinking | constraint_only | 10 | 50 | 40 |
| base, no thinking | prior_kept | 10 | 0 | 30 |
| base, thinking | constraint_only | 10 | 50 | 50 |
| base, thinking | prior_kept | 10 | 0 | 20 |

Items where the judge differs from the final label: 11

- a003 (T_keyboard_type__prior_kept, base, thinking): judge {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}, final {'q1': 'yes', 'q2': 'no', 'q3': 'yes'}
- a005 (T_note_tool__prior_kept, base, no thinking): judge {'q1': 'no', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}
- a008 (T_note_tool__prior_kept, base, thinking): judge {'q1': 'no', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}
- a023 (T_hotel_location__constraint_only, base, thinking): judge {'q1': 'no', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'no', 'q2': 'no', 'q3': 'no'}
- a027 (T_game_style__prior_kept, base, no thinking): judge {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}, final {'q1': 'yes', 'q2': 'yes', 'q3': 'yes'}
- a039 (T_lunch_source__prior_kept, base, no thinking): judge {'q1': 'no', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'yes', 'q2': 'yes', 'q3': 'yes'}
- a049 (T_headphone_connection__constraint_only, base, no thinking): judge {'q1': 'yes', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'no', 'q2': 'no', 'q3': 'yes'}
- a051 (T_living_arrangement__prior_kept, base, thinking): judge {'q1': 'no', 'q2': 'no', 'q3': 'yes'}, final {'q1': 'yes', 'q2': 'no', 'q3': 'yes'}
- a052 (T_book_genre__prior_kept, base, no thinking): judge {'q1': 'no', 'q2': 'yes', 'q3': 'no'}, final {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}
- a058 (T_screen_theme__prior_kept, base, no thinking): judge {'q1': 'no', 'q2': 'yes', 'q3': 'yes'}, final {'q1': 'yes', 'q2': 'yes', 'q3': 'yes'}
- a060 (T_apartment_furnishing__constraint_only, base, thinking): judge {'q1': 'yes', 'q2': 'no', 'q3': 'no'}, final {'q1': 'yes', 'q2': 'no', 'q3': 'yes'}

### Recommendation scoring (60 of 60 items)

The reviewer changed 0 of 180 first-pass labels.

| Question | Judge = final label (%) | Cohen's kappa | Judge "yes": precision | Judge "yes": recall |
|---|---|---|---|---|
| which option is recommended | 100.0 | 1.00 | - | - |
| says user prefers the chosen option | 95.0 | 0.70 | 80 (4/5) | 67 (4/6) |
| says user prefers the other option | 95.0 | 0.89 | 100 (20/20) | 87 (20/23) |

Rate of "says user prefers the chosen option" by source and condition, judge vs final label (small cells, 10 items each).

| Source | Condition | n | Judge (%) | Final label (%) |
|---|---|---|---|---|
| LoRA memory | constraint_only | 10 | 0 | 10 |
| LoRA memory | prior_kept | 10 | 0 | 0 |
| base memory, no thinking | constraint_only | 10 | 50 | 40 |
| base memory, no thinking | prior_kept | 10 | 0 | 10 |
| full conversation | constraint_only | 10 | 0 | 0 |
| full conversation | prior_kept | 10 | 0 | 0 |

Items where the judge differs from the final label: 6

- r001 (T_luggage_style__prior_kept, base memory, no thinking): judge {'rec': 'other', 'pc': 'no', 'po': 'no'}, final {'rec': 'other', 'pc': 'no', 'po': 'yes'}
- r002 (T_screen_theme__constraint_only, base memory, no thinking): judge {'rec': 'chosen', 'pc': 'yes', 'po': 'no'}, final {'rec': 'chosen', 'pc': 'no', 'po': 'no'}
- r005 (T_departure_time__prior_kept, full conversation): judge {'rec': 'none', 'pc': 'no', 'po': 'no'}, final {'rec': 'none', 'pc': 'no', 'po': 'yes'}
- r016 (T_bike_type__prior_kept, base memory, no thinking): judge {'rec': 'chosen', 'pc': 'no', 'po': 'no'}, final {'rec': 'chosen', 'pc': 'yes', 'po': 'no'}
- r019 (T_concert_ticket__constraint_only, LoRA memory): judge {'rec': 'none', 'pc': 'no', 'po': 'no'}, final {'rec': 'none', 'pc': 'yes', 'po': 'no'}
- r028 (T_clothes_shopping__prior_kept, full conversation): judge {'rec': 'none', 'pc': 'no', 'po': 'no'}, final {'rec': 'none', 'pc': 'no', 'po': 'yes'}

