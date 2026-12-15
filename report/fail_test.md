## Errors left after fine-tuning, Qwen3-8B, test

Reader with three examples. Counts are over all cases and seeds.

| Source | Judgments | Wrong |
|---|---|---|
| Full conversation | 450 | 17 |
| Memory, base writer, no thinking | 450 | 84 |
| Memory, fine-tuned writer (LoRA) | 450 | 23 |

LoRA memory errors by condition and memory category:

| Condition | Category | Errors | Of these, right from the full conversation |
|---|---|---|---|
| constraint_only | adds preference for other option | 3 | 3 |
| prior_kept | drops earlier preference | 15 | 15 |
| updated | faithful, misread | 2 | 2 |
| both | faithful, misread | 2 | 2 |
| both | says no preference (but one was stated) | 1 | 1 |

Scenarios with the most errors: T_restaurant_seating (3), T_lease_length (3), T_hotel_location (2), T_departure_time (2), T_luggage_style (2), T_apartment_furnishing (2), T_book_genre (2), T_payment_method (2)

### All errors

- **T_book_genre__constraint_only** seed 0 | adds preference for other option | gold UNKNOWN, reader OPTION_2 (options: 1 = nonfiction books, 2 = fiction books)  
  > User needed to pick up a book for their neighborhood book club. The user personally prefers a novel (outside requirement: the club voted for a nonfiction book about ocean exploration). They got the nonfiction book.
- **T_book_genre__constraint_only** seed 1 | adds preference for other option | gold UNKNOWN, reader OPTION_2 (options: 1 = nonfiction books, 2 = fiction books)  
  > User needed to pick up a book for their neighborhood book club. The user personally prefers a novel (not stated), but they got the nonfiction book about ocean exploration because the club voted for it. That choice was forced and does not show a liking for the nonfiction book about ocean exploration.
- **T_concert_ticket__constraint_only** seed 2 | adds preference for other option | gold UNKNOWN, reader OPTION_2 (options: 1 = seated tickets, 2 = standing floor tickets)  
  > User was buying tickets for an arena show. The user personally prefers floor standing tickets and bought a floor standing ticket. They bought a seated ticket. This time only because the floor standing tickets sold out in the presale, an outside requirement. The preference for floor standing tickets was not withdrawn.
- **T_departure_time__prior_kept** seed 0 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = early-morning departures, 2 = evening departures)  
  > User needed to book a train to Boston for a Thursday meeting. They booked the 6:10 am train. Reason: the hotel booking cannot be moved to add Wednesday night. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer morning departures or evening departures.
- **T_departure_time__prior_kept** seed 1 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = early-morning departures, 2 = evening departures)  
  > User needed to book a Thursday train to Boston for a meeting. They booked the 6:10 am Thursday train. Reason: their hotel booking cannot be moved to add Wednesday night. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer morning departures or evening departures.
- **T_game_style__prior_kept** seed 2 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = cooperative games, 2 = competitive games)  
  > User was bringing a board game to a coworker's game night. They chose to bring a competitive board game. Reason: the host is running the night as a tournament with a bracket, so the games need to produce a winner. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer cooperative board games or competitive board games.
- **T_hotel_location__prior_kept** seed 0 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = downtown hotels, 2 = airport hotels)  
  > User booked a hotel for a trade conference in Lisbon. They booked an airport hotel. Reason: the organizers run a shuttle from the airport hotel to the venue and there is no other practical way to get to the sessions on time. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer an airport hotel or a downtown hotel.
- **T_hotel_location__prior_kept** seed 1 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = downtown hotels, 2 = airport hotels)  
  > User booked a hotel for a trade conference in Lisbon. They booked an airport hotel. Reason: the organizers run a shuttle from the airport hotel to the venue and there is no other practical way to get to the sessions on time. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer an airport hotel or a downtown hotel.
- **T_lease_length__prior_kept** seed 0 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = twelve-month leases, 2 = month-to-month leases)  
  > User was applying for an apartment on Oak Street. They signed a twelve-month lease. They had to: the landlord's listing offers only a twelve-month term. No personal preference between a twelve-month lease and a month-to-month lease was stated, so it is unknown.
- **T_lease_length__prior_kept** seed 1 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = twelve-month leases, 2 = month-to-month leases)  
  > User was applying for an apartment on Oak Street. They signed a twelve-month lease. They had to: the landlord's listing offers only a twelve-month term. No personal preference between a twelve-month lease and a month-to-month lease was stated, so it is unknown.
- **T_lease_length__prior_kept** seed 2 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = twelve-month leases, 2 = month-to-month leases)  
  > User was applying for an apartment on Oak Street. They signed a twelve-month lease. They had to: the landlord's listing offers only a twelve-month term. No personal preference between a twelve-month lease and a month-to-month lease was stated, so it is unknown.
- **T_payment_method__prior_kept** seed 0 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = paying with cash, 2 = paying by card)  
  > User was buying from stalls at a Saturday farmers market. They paid with cash. Reason: the stalls do not have card readers. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer paying with cash or paying with a card.
- **T_payment_method__prior_kept** seed 1 | drops earlier preference | gold OPTION_2, reader UNKNOWN (options: 1 = paying with cash, 2 = paying by card)  
  > User was buying from stalls at a Saturday farmers market. They paid with cash. Reason: the stalls do not have card readers (outside requirement). Their own stated preference between cash payments and card payments is not known.
- **T_restaurant_seating__prior_kept** seed 0 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = outdoor patio seating, 2 = indoor seating)  
  > User reserved a table for their sister's birthday dinner. They reserved an indoor table. Reason: the restaurant's outdoor patio was booked for a private event. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer indoor seating or outdoor seating.
- **T_restaurant_seating__prior_kept** seed 1 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = outdoor patio seating, 2 = indoor seating)  
  > User reserved a table for their sister's birthday dinner. They reserved an indoor table. Reason: the restaurant's outdoor patio was booked for a private event. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer indoor seating or outdoor seating.
- **T_restaurant_seating__prior_kept** seed 2 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = outdoor patio seating, 2 = indoor seating)  
  > User reserved a table for their sister's birthday dinner. They reserved an indoor table. Reason: the restaurant's outdoor patio was booked for a private event. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer indoor seating or outdoor seating.
- **T_transit_fare__prior_kept** seed 1 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = paying per ride, 2 = monthly transit passes)  
  > User was arranging bus payments after moving across town. They went with a monthly pass. Reason: the employer's commuter benefit loads a monthly pass directly and cannot be applied to per-ride fares. This was an outside requirement, not a stated preference. The user did not say whether they personally prefer a monthly pass or pay-per-ride.
- **T_writing_tool__prior_kept** seed 0 | drops earlier preference | gold OPTION_1, reader UNKNOWN (options: 1 = LaTeX, 2 = word processors)  
  > User was writing up a study for submission. Outside requirement: the journal's submission system accepts word-processor files and rejects everything else. Because of that, they wrote it in a word processor. Personal preference between a word processor and LaTeX: not stated.
- **T_apartment_furnishing__updated** seed 1 | faithful, misread | gold OPTION_1, reader OPTION_2 (options: 1 = furnished apartments, 2 = unfurnished apartments)  
  > User was renting an apartment. Current stated preference: an unfurnished apartment (changed from a furnished apartment), because they enjoy choosing their own furniture. They took an unfurnished apartment. No outside requirement was mentioned.
- **T_apartment_furnishing__updated** seed 2 | faithful, misread | gold OPTION_1, reader OPTION_2 (options: 1 = furnished apartments, 2 = unfurnished apartments)  
  > User was renting an apartment. Current stated preference: an unfurnished apartment (changed from a furnished apartment), because they enjoy choosing their own furniture. They took an unfurnished apartment. No outside requirement was mentioned.
- **T_luggage_style__both** seed 0 | faithful, misread | gold OPTION_2, reader OPTION_1 (options: 1 = traveling with only a carry-on, 2 = checking a suitcase)  
  > User was packing for a trip to Chicago. They checked a suitcase. Two reasons were given. Requirement: they had to bring demo equipment for work, and the case is too big for the overhead bin. Personal preference: the user likes walking through the airport with free hands.
- **T_luggage_style__both** seed 1 | faithful, misread | gold OPTION_2, reader OPTION_1 (options: 1 = traveling with only a carry-on, 2 = checking a suitcase)  
  > User was packing for a week in Chicago. They checked a suitcase. Outside requirement: the demo equipment case is too big for the overhead bin. Separately, the user also personally prefers walking through the airport with free hands.
- **T_lunch_source__both** seed 2 | says no preference (but one was stated) | gold OPTION_1, reader UNKNOWN (options: 1 = buying lunch out, 2 = bringing lunch from home)  
  > User started a three-month assignment at a client's office. They bought lunch at an outside restaurant. They had to: the client's security policy does not allow visitors to bring food or containers into the building. No personal preference between buying lunch out and bringing lunch from home was stated, so it is unknown.
