# 2 · Feature matrix with real S/T

My ticket in the team: **check where today's features sit in the course feature matrix, and replace our guessed y-axis with real S/T.**

![Feature matrix](../images/feature-matrix.png)

## What S/T is

From the course's TARS framework: S/T is *the share of the intended audience getting lasting value* from a feature.

| Letter | Meaning | How we measured it |
|---|---|---|
| **A** · Adopted | Share of the target who used the feature | Devices that used it ÷ all 2,620 active app devices (app_events, May–Oct 2026) |
| **R** · Retained | Share of adopters who kept using it | Adopters who used it in 4+ different weeks |
| **S** · Satisfied | Share of retained users who are happy | Survey respondents who rated it 4 or 5 out of 5 (Oct 2026) |

**S/T = A × R × S.** The course defines each letter as a share of the step before, so multiplying them gives satisfied users ÷ target:

```
A × R × S
= (adopted ÷ target) × (retained ÷ adopted) × (satisfied ÷ retained)
= satisfied ÷ target
= S/T
```

We multiply instead of counting directly because the survey can't be linked to app users: there is no shared ID between `survey.csv` and `app_events.csv`.

## Results

| Feature | A | R | S | **S/T** | Quadrant | Move from the team draft |
|---|---|---|---|---|---|---|
| Show ticket | 78.2% | 98.5% | 58.4% | **45.0%** | Core | Confirmed |
| Saved-stop departures | 93.4% | 94.2% | 46.3% | **40.8%** | Core, at risk | Liability → Core |
| Buy ticket | 45.2% | 93.3% | 53.2% | **22.5%** | Core, just above the line | Added |
| Disruption alerts | 22.3% | 99.8% | 56.5% | **12.6%** | Liability (reach problem) | Added |
| Journey search | 30.1% | 99.4% | 37.9% | **11.3%** | Liability (importance to discuss) | Core → Liability |
| Live map | 28.1% | 44.8% | 67.0% | **8.4%** | Project feature | Over-performing → Project |
| SL-kort scan | 13.6% | 88.2% | 18.8% | **2.3%** | Liability (re-measure after 6.3) | Core → Liability |
| Favourites | – | – | – | – | Not placed: the log only records adding a favourite, not using one | – |

Reproduce with [`analysis/st_feature_matrix.py`](../analysis/st_feature_matrix.py).

## Why the line is at 20%

The course gives no S/T benchmark. Sorted, our results split into two groups:

- **High:** Show ticket 45 · Saved-stop departures 41 · Buy ticket 22
- **Low:** Disruption alerts 13 · Journey search 11 · Live map 8 · SL-kort scan 2

The low group is close together, with a clear step up to Buy ticket. We put the line in that gap. **Any line from 13% to 22% gives the same matrix**, so the conclusion doesn't depend on the exact number.

## Reading the quadrants (course definitions)

- **Core:** strong S/T in a strategically important feature. Keep it and grow its audience.
- **Liability:** "important, but not delivering". Prioritise above other feature work.
- **Over-performing:** strong S/T, less central to the strategy.
- **Project features:** weak S/T, less central. Improve, kill or replace.

The x-axis (strategic importance) is the team's judgement of how central a feature is to SL's priorities. Only the y-axis is measured.

## Sensitivity checks

| Check | Result |
|---|---|
| Only data after the redesign (from 15 June) | Saved-stop departures: 38.8%, still Core |
| Looser retention (2+ weeks instead of 4+) | Live map: 17%, still under 20% |
| Narrower target for SL-kort scan (only accounts that bought an SL-kort) | 17%, still under 20%, but only 71 linked devices |
| Narrower target for alerts (only devices that got an alert) | 56%, would be Core, so the problem is reach, not value |

## Limits

- A and R come from app data, S from a separate survey (different people). Read S/T as a ranking, not an exact share.
- The course measures S among retained users; we can't filter the survey that way.
- The target T is all active app devices. For features with a narrower audience (SL-kort scan, alerts) A is likely too low.
- The SL-kort scan survey ran in October, right when the 6.3 fix came out, so its satisfaction may be too low.
