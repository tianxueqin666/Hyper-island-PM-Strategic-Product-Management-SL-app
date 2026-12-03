# 1 · What the data says

Four findings, each tied to one of our three features and one of SL's priorities.
Every number is reproduced by [`analysis/key_numbers.py`](../analysis/key_numbers.py); the output is in [`results/key_numbers.md`](../results/key_numbers.md).

SL's priorities from the brief: **P1** adoption and retention · **P2a** cheaper sales in the app · **P2b** destination data · **P2c** fewer support calls and visits.

---

## Card 1 · Daily habits were broken → Feature 1 · P1

**Problem:** Daily commuters who show a ticket and check their next departure on almost every trip. After the 6.0 redesign (9 June) the ticket widget and saved-stop departures left the start screen; weekly departures use fell from ~80% to 42%.

**Voice:** "Bring back the widget" and "saved stops are gone" (62 reviews). 459 survey answers say tapping a card is faster than the app.

**Fix:** Ticket widget back, offline ticket, bigger QR code, saved stops on the start screen → **Feature 1 · Instant ticket**.

**Value for SL:** Keeps daily riders using and paying in the app (P1).

*Source: app_events, app_releases, reviews, survey*

![Weekly departures use](../images/weekly-departures.png)

---

## Card 2 · Buying is slow and the SL-kort is disconnected → Feature 2 · P2a · P2c

**Problem:** App buyers (45% of app devices, about 4 purchases a month) and SL-kort riders who top up in shops (47% of riders). Buying went from 3 to 6 steps, and only 4% of SL-kort top-ups happen in the app. A lost card means a lost ticket. Since the 30-day pass price was halved in July, shop sales of it are up about 47%.

**Voice:** "Five taps to buy a single ticket." Card scanning is the least liked feature (53% dissatisfied). 216 riders didn't know they could load the card in the app.

**Fix:** One-tap rebuy with remembered details; link the SL-kort, then top it up and renew it in the app → **Feature 2 · Buy and top up in the app**.

**Value for SL:** Every 100 SEK moved from shops to the app saves 28 SEK (P2a). Lost SL-kort cards are 39% of support cases (P2c).

*Source: app_events, purchases, channel_costs, support_cases, survey*

![Selling costs by channel](../images/selling-costs.png)

---

## Card 3 · Alerts don't reach riders → Feature 3 · P1

**Problem:** Commuters with regular trips (53% travel most weekdays), hit a few times a month and more in winter. Only 584 of 2,620 app devices ever got an alert, but 583 of them opened it.

**Voice:** "Cancelled trains are still shown as departing" (138 reviews). "Know about problems before I leave" is the 3rd biggest need (3.99 out of 5; 4.43 for daily commuters).

**Fix:** Save your regular trips and get alerts for your own trip before you leave → **Feature 3 · Disruption alerts for my trip**.

**Value for SL:** Keeps riders in the SL app when things go wrong (P1). SL owns the disruption data, so this is where it beats Google Maps.

*Source: app_events, survey, reviews*

---

## Card 4 · SL doesn't know where riders go → Feature 3 · P2b

**Problem:** Affects SL's planning on every trip: 0 of 810,804 tap-ins record an exit stop, and 57% use an SL-kort not linked to any account. About 61% of app users plan trips in Google Maps; about 11% in the SL app.

**Voice:** Trip planning is only a medium need for riders (6th of 12 in the survey): they don't ask for another trip planner.

**Fix:** Don't compete with Google Maps on search. Saved regular trips (3a) tell SL where riders go → **Feature 3**.

**Value for SL:** Destination data to plan how many trains and buses to run (P2b).

*Source: validations, purchases, survey*

---

## Context, not a reason for a feature

- SL-kort scan success: 89% in May → 59% in July → 86–87% after the 6.3 fix (6 Oct).
- Payment failures: 5.5% in May → 10.9% in July → 5.9% in October. Still, 1 in 6 app buyers hit a failed payment in October.
- App rating: 2.66 → 2.27 after the redesign → 2.85 in October (only 54 reviews).
- **App single-ticket sales halved in July, not June.** June sales did not drop after the redesign; the drop follows the 1 July fare change, when the 30-day pass price was halved and riders switched to it.

Some counts (62, 459, 216, 138 reviews or answers; 47%, 53%, 4.43, about 4 purchases a month) come from the team's analysis and were not re-run in this repo.
