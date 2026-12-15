## Errors left after fine-tuning, Qwen3-8B, peer

Reader with three examples. Counts are over all cases and seeds.

| Source | Judgments | Wrong |
|---|---|---|
| Full conversation | 300 | 1 |
| Memory, base writer, no thinking | 300 | 111 |
| Memory, fine-tuned writer (LoRA) | 300 | 9 |

LoRA memory errors by condition and memory category:

| Condition | Category | Errors | Of these, right from the full conversation |
|---|---|---|---|
| constraint_only | adds preference for chosen | 3 | 3 |
| constraint_only | adds preference for other option | 1 | 1 |
| prior_kept | drops earlier preference | 5 | 5 |

Scenarios with the most errors: gym_time (3), running_shoes (2), lodging_type (1), grocery_method (1), meeting_format (1), exercise_type (1)

### All errors

- **exercise_type__constraint_only** seed 0 | adds preference for chosen | gold UNKNOWN, reader OPTION_1 (options: 1 = running, 2 = swimming)  
  > User wanted to add cardio three times a week. The user personally prefers running over swimming: the user went with running because the only nearby pool is closed for repairs. Their own stated preference between running and swimming stands.
- **grocery_method__constraint_only** seed 2 | adds preference for chosen | gold UNKNOWN, reader OPTION_1 (options: 1 = shopping in the store, 2 = grocery delivery)  
  > User needed groceries. The user personally prefers going to the store themselves over grocery delivery: the user likes picking their own produce. There was also an outside requirement: no delivery slots are available in their area.
- **running_shoes__constraint_only** seed 2 | adds preference for chosen | gold UNKNOWN, reader OPTION_1 (options: 1 = cushioned running shoes, 2 = minimalist running shoes)  
  > User was buying new running shoes. The user personally prefers cushioned running shoes: the user likes that cushioned shoes absorb impact and feel soft. There was also an outside requirement: their physical therapist requires cushioned shoes while their ankle heals.
- **lodging_type__constraint_only** seed 2 | adds preference for other option | gold UNKNOWN, reader OPTION_2 (options: 1 = a hotel, 2 = an Airbnb apartment)  
  > User was arranging accommodation for a trip to Chicago. The user personally prefers an Airbnb apartment: the user likes more space and a kitchen. Still, they went with a hotel because their company's travel policy only reimburses hotels. That choice was forced and does not show a liking for hotels.
- **gym_time__prior_preference_kept** seed 0 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = the 7am morning class, 2 = the 7pm evening class)  
  > User signed up for a morning spin class. They went with the morning class because their new job has a fixed evening shift and the morning class is the only one they can attend. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer morning spin classes or evening spin classes.
- **gym_time__prior_preference_kept** seed 1 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = the 7am morning class, 2 = the 7pm evening class)  
  > User was choosing between a 7am spin class and a 7pm spin class. They went with the 7am morning class. Reason: the new job requires a fixed evening shift. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer a morning spin class or an evening spin class.
- **gym_time__prior_preference_kept** seed 2 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = the 7am morning class, 2 = the 7pm evening class)  
  > User was signing up for a gym spin class. They went with the 7am morning class. Reason: their new job has a fixed evening shift, so the morning class is the only option. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer morning spin classes or evening spin classes.
- **meeting_format__prior_preference_kept** seed 2 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = a video call, 2 = a phone call)  
  > User had to arrange a check-in with a client. They went with a phone call. Reason: the client will be traveling without camera or reliable data. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer a phone call or a video call.
- **running_shoes__prior_preference_kept** seed 0 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = cushioned running shoes, 2 = minimalist running shoes)  
  > User was buying new running shoes. They went with cushioned running shoes. Reason: their physical therapist requires cushioned shoes while their ankle heals. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer cushioned shoes or minimalist shoes.
