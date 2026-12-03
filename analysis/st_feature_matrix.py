"""
Ticket 1 - S/T per feature for the feature matrix (SL case, Project 1).

S/T = A x R x S  (TARS: share of the target who get lasting value)
  A = devices that used the feature / all active app devices   (app_events.csv)
  R = adopters who used the feature in 4+ different weeks        (app_events.csv)
  S = share rating 4-5 among respondents who answered that item  (survey.csv)

Cut-off used in the matrix: S/T >= 20% = high (team choice, no course benchmark).
Caveat: A/R and S come from different people, so use S/T to rank, not as exact shares.

Usage:  python3 st_feature_matrix.py "path/to/SL case data pack"
"""
import sys
import pandas as pd

folder = sys.argv[1] if len(sys.argv) > 1 else "."

events = pd.read_csv(f"{folder}/app_events.csv",
                     usecols=["event_time", "device_id", "event_name"],
                     parse_dates=["event_time"])
survey = pd.read_csv(f"{folder}/survey.csv")
events["week"] = events.event_time.dt.to_period("W")
active_devices = events.device_id.nunique()

FEATURES = {
    # feature: (app_events event name, survey satisfaction column)
    "Show ticket":       ("ticket_show",        "sat_show_ticket"),
    "Departures":        ("departures_view",    "sat_departures"),
    "Buy ticket":        ("payment_success",    "sat_buy_ticket"),
    "Journey search":    ("journey_search",     "sat_journey_search"),
    "Disruption alerts": ("alert_open",         "sat_disruption_alerts"),
    "Live map":          ("live_map_open",      "sat_live_map"),
    "SL-kort scan":      ("sl_kort_scan_start", "sat_slkort_scan"),
    # Favourites: only 'favourite_add' is logged (no 'use'), so R cannot be measured.
}

rows = []
for name, (event, sat_col) in FEATURES.items():
    used = events[events.event_name == event]
    A = used.device_id.nunique() / active_devices
    R = (used.groupby("device_id").week.nunique() >= 4).mean()
    answers = survey[sat_col].dropna()
    S = (answers >= 4).mean()
    rows.append({"feature": name, "A": A, "R": R, "S": S,
                 "survey_n": len(answers), "S/T": A * R * S})

out = pd.DataFrame(rows).sort_values("S/T", ascending=False)
out["high (>=20%)"] = out["S/T"] >= 0.20
print(f"Active app devices: {active_devices}")
print(out.to_string(index=False, formatters={c: "{:.0%}".format for c in ["A", "R", "S", "S/T"]}))
