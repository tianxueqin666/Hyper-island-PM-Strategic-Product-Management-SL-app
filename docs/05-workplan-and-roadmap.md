# 5 · Workplan and roadmap

## Product workplan (team version, short)

Each idea is linked to an SL priority, rated for impact and urgency, and placed in the course's sequencing matrix (Cornerstone · Important but flexible · Supporting · Non-essential).

| # | Idea | Strategic priority | Impact | Why this impact | Urgency | Why this urgency | Sequence category | Depends on | Quarter |
|---|---|---|---|---|---|---|---|---|---|
| 1a | Ticket widget back | P1 | High | Used daily to show the ticket; top rider need (4.11/5) | High | Redesign removed it; quick win, code exists | Cornerstone | | Q1 |
| 1b | Lock-screen and wallet pass | P1 | High | Even faster ticket | Low | Widget first; needs Apple/Google | Important but flexible | 1a, 1c | Q3 |
| 1c | Offline ticket | P1 | Medium | Rare but serious: no ticket, risk of a fine | High | Widget needs it without signal | Supporting | | Q1 |
| 1d | Bigger, brighter QR code | P1 | Low | Few riders affected | High | Cheap; ships with the widget | Supporting | | Q1 |
| 1e | Saved stops on the start screen | P1 | High | 90% check departures; top need | High | Redesign removed it; risk of losing riders to Google Maps | Cornerstone | | Q2 |
| 2a | One-tap rebuy | P1 · P2a | High | 99% of purchases repeat the last ticket | High | Redesign made buying slower | Cornerstone | 2b | Q1 |
| 2b | Remember rider details | P1 | High | Saves time, but only with 2a | High | 2a needs it first | Cornerstone | | Q1 |
| 2c | Payment retry and fallback | P1 · P2c | Low | Few failures and support cases | Low | Nothing depends on it | Non-essential | | Q5–Q6 |
| 2d | Link SL-kort to account | P2a · P2c | High | Half of riders use an SL-kort; scanning failed a lot before 6.3 | High | Base for 2e and 2f | Cornerstone | | Q2 |
| 2e | SL-kort top-up and auto-renew | P2a | High | Every 100 SEK moved from shops saves 28 SEK | High | SL priority; shop costs keep growing | Cornerstone | 2d | Q2 |
| 2f | Block and recover a lost card | P2c | High | Biggest support issue and unmet need | Low | Needs 2d and SL's card system | Important but flexible | 2d | Q3 |
| 2g | "You can load your card here" message | P1 | Medium | Many don't know they can load the card in the app | High | Cheap; ships with 2e | Supporting | 2e | Q2 |
| 3a | Save regular trips | P2b · P1 | High | Only way to learn where riders get off | High | 3c, 3d and 3e need it | Cornerstone | | Q1 |
| 3b | Follow a departure | P1 | Low | Only for one-off trips | Low | Nothing depends on it | Non-essential | 3a | Q5–Q6 |
| 3c | Personal disruption alerts | P1 | High | Commuters' top need (4.43/5) | High | SL's edge over Google Maps | Cornerstone | 3a | Q2 |
| 3d | Alternative route | P1 | Medium | Google Maps already does it | Low | Comes after alerts | Important but flexible | 3c | Q5–Q6 |
| 3e | One-tap compensation | P1 · P2c | High | Worst-rated feature; 308 refund cases | Low | Needs 3a, 3c and SL's claims team | Important but flexible | 3a, 3c | Q4 |

Two wordings differ from the team spreadsheet: 2e uses the per-100-SEK saving instead of a sample-based yearly total, and 2d notes that scanning was fixed in 6.3.

### Ordering rules

1. What others depend on comes first (2b before 2a, 2d before 2e and 2f, 3a before 3c).
2. Cornerstone items go in Q1–Q2, the six months of the brief.
3. Supporting items ship with what they support (1d with 1a, 2g with 2e).
4. Important but flexible items start from Q3, often because they need a partner first (Apple and Google, SL's card system, SL's claims team).
5. Non-essential items are left to Q5–Q6.

## Roadmap · 18 months from January 2027

```mermaid
gantt
    title SL app roadmap (Q1–Q2 concrete, Q3–Q6 direction)
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y
    section 1 · Instant ticket
    1a Ticket widget back            :2027-01-01, 90d
    1c Offline ticket                :2027-01-01, 90d
    1d Bigger, brighter QR           :2027-01-01, 60d
    1e Saved stops on start screen   :2027-03-01, 120d
    1b Lock-screen and wallet pass   :2027-07-01, 120d
    section 2 · Buy and top up
    2b + 2a One-tap rebuy            :2027-01-01, 90d
    2d Link SL-kort to account       :2027-03-01, 90d
    2e Top-up and auto-renew + 2g    :2027-05-01, 60d
    2f Block and recover a lost card :2027-07-01, 120d
    2c Payment retry and fallback    :2028-01-01, 180d
    section 3 · Disruption alerts
    3a Save regular trips            :2027-01-01, 90d
    3c Personal disruption alerts    :2027-04-01, 90d
    3e One-tap compensation          :2027-10-01, 120d
    3d Alternative route             :2028-01-01, 180d
    3b Follow a departure            :2028-01-01, 180d
    section Open questions
    Destination data: decide how to get it :2028-01-01, 90d
    Destination data: build it       :2028-04-01, 90d
    Live map: improve, kill or replace :2028-01-01, 180d
    Account-first tickets, incl. 65+ :2028-01-01, 180d
```

Bars that start late in one quarter and run into the next show work that begins before its release quarter (for example, 2d starts in late Q1 so 2e can ship in Q2). The end of June 2027 marks the end of the six months in the brief.
