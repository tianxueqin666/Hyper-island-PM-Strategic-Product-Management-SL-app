# SL app · feature strategy for the next 18 months

**Hyper Island · Product Management programme · Course 4: Strategic Product Management · Project 1 (group of four)**

SL, Stockholm's public transport company, asked for a product strategy for its app: three features for the next six months, the problem each one solves, its value for riders and for SL, and a work plan by quarter (Q1–Q2 concrete, Q3–Q6 broader). We worked from a data pack of nine files: app events, survey, reviews, support cases, purchases, prices, selling costs and tap-ins.

SL's priorities from the brief: **P1** adoption and retention · **P2a** cheaper sales in the app · **P2b** destination data · **P2c** fewer support calls and visits.

## The short version

The June 2026 redesign broke the two things riders use every day: showing a ticket and checking the next departure. Meanwhile SL pays shops 30 SEK for every 100 SEK they sell, has no idea where riders get off, and sends disruption alerts that reach only one in five app users.

**Direction:** from a ticket machine to the rider's daily travel companion. First restore what the redesign broke, then move the SL-kort into the app, then learn riders' regular trips.

| Feature | What it does | Value for riders | Value for SL |
|---|---|---|---|
| **1 · Instant ticket** | Ticket widget back, offline ticket, bigger QR code, saved stops on the start screen | Through the gate in one tap, with or without signal | Keeps daily riders in the app (P1) |
| **2 · Buy and top up in the app** | One-tap rebuy; link the SL-kort, top it up and auto-renew it in the app | No shop visit, no five-tap checkout | 28 SEK saved per 100 SEK moved from shops (P2a); fewer lost-card cases (P2c) |
| **3 · Disruption alerts for my trip** | Save regular trips, get alerts for your own trip before you leave | Warned before leaving home | Beats Google Maps with SL's own data (P1); learns where riders get off (P2b) |

## Key findings

![Weekly departures use](images/weekly-departures.png)

- Weekly departures use fell from ~80% to 42% the week after the redesign and is only back to ~64% in October.
- Shops bring in 36% of ticket money but cause 80% of per-sale selling costs; only 4% of SL-kort top-ups happen in the app, though half of shop top-up riders already have the app.
- Lost or stolen SL-kort cards are 39% of all support cases, and 95% of the cases that can never be solved are lost cards.
- None of 810,804 tap-ins records an exit stop.
- Only 584 of 2,620 app devices ever got an alert, yet 583 of them opened one.

![Feature matrix with real S/T](images/feature-matrix.png)

Only three of today's features clear our 20% S/T line: Show ticket, Saved-stop departures and Buy ticket. Disruption alerts, Journey search and SL-kort scan are strategically important but not delivering (Liability).

## From our FigJam board

The analysis and strategy were built on a shared team board in FigJam. The images below are exported from my part of it. The full board is a private team workspace: [open on FigJam](https://www.figma.com/board/ExOWSXPoW9n38UbtWjYRq1/) (access on request).

### Step 1 · What the data says

Each dataset got its own analysis panel with a finding, a link to the brief and the chart behind it.

| | |
|---|---|
| ![What each release changed](images/board/05-app-events-releases.png) **App events:** the June redesign broke weekly departures use | ![Ticket purchase funnel](images/board/06-app-events-purchase-funnel.png) **App events:** the purchase flow went from 3 to 6 steps; payment failures by month |
| ![What riders use instead](images/board/07-survey-what-riders-use-instead.png) **Survey:** riders plan in Google Maps and pay by tapping a card | ![Where SL's sales costs go](images/board/08-purchases-sales-costs.png) **Purchases:** shops bring 36% of revenue but 80% of channel costs |
| ![Support cases](images/board/09-support-cases.png) **Support cases:** lost SL-kort cards are the #1 reason riders contact SL | ![What reviews complain about](images/board/10-reviews-complaints.png) **Reviews:** the redesign created four new complaints |

![Summary of the whole board](images/board/04-data-summary.png)

### Step 2 · Where the features stand and where ours move them

![Feature matrix before and after](images/board/01-feature-matrix-before-after.png)

### Step 3 · Three features and the 18-month plan

![Feature maps](images/board/02-feature-maps.png)

![Roadmap, 18 months](images/board/03-roadmap-18-months.png)

## What's in this repo

| Path | What |
|---|---|
| [`docs/01-data-findings.md`](docs/01-data-findings.md) | Four data cards: problem, rider voice, fix, value for SL |
| [`docs/02-feature-matrix.md`](docs/02-feature-matrix.md) | S/T method (A × R × S), results, the 20% cut-off, sensitivity checks, limits |
| [`docs/03-strategic-priorities.md`](docs/03-strategic-priorities.md) | SL's priorities with goals, measurable targets and evidence |
| [`docs/04-feature-maps.md`](docs/04-feature-maps.md) | One course-format feature map per feature |
| [`docs/05-workplan-and-roadmap.md`](docs/05-workplan-and-roadmap.md) | Product workplan, sequencing and the 18-month roadmap |
| [`images/board/`](images/board/) | Analysis panels, feature matrix, feature maps and roadmap exported from the team FigJam board |
| [`analysis/`](analysis/) | Python scripts that reproduce every number and chart |
| [`results/`](results/) | Script output: key numbers and S/T per feature |
| [`data/`](data/) | Where to put the course data pack (not included) |

## Run it

```bash
pip install -r analysis/requirements.txt
# put the data pack CSVs in data/ (see data/README.md)
python3 analysis/key_numbers.py data > results/key_numbers.md
python3 analysis/st_feature_matrix.py data
python3 analysis/make_charts.py data images
```

## Course frameworks used

- **Feature strategy in three steps:** measure → identify opportunities → prioritise
- **TARS** (Target, Adopted, Retained, Satisfied) and **S/T**, the share of the target getting lasting value
- **Feature matrix:** Core, Over-performing, Liability, Project features
- **Feature map:** target population, user value (problem, frequency, severity), business value
- **Strategic priority map**, **product workplan** (impact × urgency) and **sequencing matrix**

## My part

I analysed all nine data files, checked the team's feature matrix against real S/T (my ticket), and built the reproducible scripts in this repo. I also turned the team's work into a short digest: data cards, the feature matrix, updated strategic priorities, merged feature maps and the roadmap. The features, workplan ratings and final quarters were decided together as a team.

## Limits

- S/T multiplies shares from app data and a separate survey that can't be linked to the same people, so it ranks features rather than measuring exact shares.
- `purchases.csv` is a sample, so money figures are shown as rates (per 100 SEK), not SL's real totals.
- Some counts come from the team's analysis of reviews and the survey and were not re-run here; they are marked in the docs.
- The data pack is a course scenario, not real SL data.
