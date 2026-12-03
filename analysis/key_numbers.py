"""
Key numbers behind the SL app strategy (data findings and data cards).

Every figure quoted in docs/01-data-findings.md is computed here, so anyone
with the course data pack can check it.

Usage:
    python3 analysis/key_numbers.py "path/to/SL case data pack" > results/key_numbers.md
"""
import sys
import pandas as pd

folder = sys.argv[1] if len(sys.argv) > 1 else "data"


def read(name, **kw):
    return pd.read_csv(f"{folder}/{name}.csv", **kw)


def pct(x):
    return f"{x:.1%}"


out = []
say = out.append

# ---------- app_events ----------
events = read("app_events", usecols=["event_time", "device_id", "event_name"],
              parse_dates=["event_time"])
events["week"] = events.event_time.dt.to_period("W").dt.start_time
events["month"] = events.event_time.dt.to_period("M")
active_devices = events.device_id.nunique()

say("# Key numbers\n")
say(f"App data: {events.event_time.min():%Y-%m-%d} to {events.event_time.max():%Y-%m-%d}, "
    f"{active_devices:,} active app devices.\n")

say("## 1. The redesign (6.0, 9 June 2026)\n")
weekly_active = events.groupby("week").device_id.nunique()
weekly_dep = events[events.event_name == "departures_view"].groupby("week").device_id.nunique()
share = (weekly_dep / weekly_active).dropna()
pre = share[(share.index >= "2026-05-04") & (share.index < "2026-06-08")]
low = share[share.index == "2026-06-15"]
octo = share[share.index >= "2026-10-05"]
say(f"- Weekly departures use (share of weekly active devices): "
    f"{pre.min():.0%}–{pre.max():.0%} before 6.0, {low.iloc[0]:.0%} in the week of 15 June, "
    f"{octo.min():.0%}–{octo.max():.0%} in October")
widget = events[events.event_name == "widget_ticket_show"].groupby("week").size()
last = widget[widget > 0].index.max()
say(f"- Ticket widget: last used in the week of {last:%d %B}; 0 uses after that")

# ---------- S/T ----------
survey = read("survey")
say("\n## 2. S/T per feature (A × R × S)\n")
features = {
    "Show ticket": ("ticket_show", "sat_show_ticket"),
    "Saved-stop departures": ("departures_view", "sat_departures"),
    "Buy ticket": ("payment_success", "sat_buy_ticket"),
    "Disruption alerts": ("alert_open", "sat_disruption_alerts"),
    "Journey search": ("journey_search", "sat_journey_search"),
    "Live map": ("live_map_open", "sat_live_map"),
    "SL-kort scan": ("sl_kort_scan_start", "sat_slkort_scan"),
}
for name, (ev, col) in features.items():
    used = events[events.event_name == ev]
    a = used.device_id.nunique() / active_devices
    r = (used.groupby("device_id").week.nunique() >= 4).mean()
    s = (survey[col].dropna() >= 4).mean()
    say(f"- {name}: {a:.1%} × {r:.1%} × {s:.1%} = **{a * r * s:.1%}**")

app_users = survey[survey.has_sl_app == True]  # noqa: E712
say("\n## 3. Competition and rider needs\n")
plan = app_users.main_planning_app.value_counts(normalize=True)
say(f"- Main planning app among SL app users: Google Maps {plan['Google Maps']:.1%}, "
    f"SL app {plan['SL app']:.1%}")
imp = survey[[c for c in survey.columns if c.startswith("imp_")]].mean().sort_values(ascending=False)
for rank, (col, v) in enumerate(imp.items(), 1):
    if col in ("imp_next_departure", "imp_disruption_before_leaving", "imp_plan_unusual_trip"):
        say(f"- {col}: {v:.2f} out of 5 (rank {rank} of {len(imp)})")

# ---------- support_cases ----------
cases = read("support_cases", parse_dates=["opened_at"])
say("\n## 4. Support cases\n")
lost = (cases.category == "Lost or stolen SL-kort").mean()
unrec = cases[cases.resolution == "Unrecoverable"]
say(f"- {len(cases):,} cases; lost or stolen SL-kort = {lost:.0%}")
say(f"- Unrecoverable: {len(unrec) / len(cases):.0%} of all cases; "
    f"{(unrec.category == 'Lost or stolen SL-kort').mean():.0%} of those are lost cards")
before = cases[(cases.opened_at >= "2025-05-01") & (cases.opened_at < "2025-11-01")]
after = cases[(cases.opened_at >= "2026-05-01") & (cases.opened_at < "2026-11-01")]
say(f"- May–Oct cases: {len(before):,} in 2025 → {len(after):,} in 2026 ({len(after) / len(before) - 1:+.0%})")

# ---------- purchases + channel_costs ----------
purchases = read("purchases", parse_dates=["purchased_at"])
costs = read("channel_costs").set_index("channel")
say("\n## 5. Selling costs\n")
rate = costs.cost_pct_of_revenue / 100
say(f"- Per 100 SEK sold: shops (Retailers) {rate['Retailers (SL-kort)'] * 100:.1f} SEK, "
    f"app {rate['App'] * 100:.1f} SEK")
revenue = purchases.groupby("channel").amount_sek.sum()
per_sale_cost = revenue * revenue.index.map(rate)
shop = "Retailers (SL-kort)"
say(f"- Shops: {revenue[shop] / revenue.sum():.0%} of ticket money, "
    f"{per_sale_cost[shop] / per_sale_cost.sum():.0%} of per-sale selling costs "
    f"(fixed costs left out: they are SL-wide, the purchases file is a sample)")
topups = purchases[purchases.carrier_type == "sl_kort"].channel.value_counts(normalize=True)
say(f"- SL-kort top-ups: shops {topups[shop]:.0%}, app {topups['App']:.0%}")
linked = purchases[purchases.carrier_type == "sl_kort"].groupby("channel").account_id.apply(
    lambda s: s.notna().mean())
say(f"- SL-kort top-ups linked to an account: app {linked['App']:.0%}, shops {linked[shop]:.0%}")
shop_riders = survey[survey.main_payment == "SL-kort, loaded at a shop"]
say(f"- Riders who mainly top up in a shop and already have the SL app: "
    f"{shop_riders.has_sl_app.mean():.1%} (n = {len(shop_riders)})")
p30 = purchases[purchases["product"].str.startswith("30-day") & (purchases.channel == shop)]
monthly = p30.groupby(p30.purchased_at.dt.to_period("M")).quantity.sum()
june = monthly[pd.Period("2026-06")]
after_july = monthly[[pd.Period(m) for m in ("2026-07", "2026-08", "2026-09", "2026-10")]].mean()
say(f"- 30-day passes sold in shops: {june:,.0f} in June → {after_july:,.0f} a month in Jul–Oct "
    f"({after_july / june - 1:+.0%}); the price was halved on 1 July")
app = purchases[purchases.channel == "App"]
singles = app[app["product"] == "Single (75 min)"].groupby(
    app.purchased_at.dt.to_period("M")).size()
say(f"- App single tickets: May {singles[pd.Period('2026-05')]:,}, June {singles[pd.Period('2026-06')]:,}, "
    f"July {singles[pd.Period('2026-07')]:,} (the drop follows the July fare change, not the June redesign)")

# ---------- validations ----------
val = read("validations", usecols=["stop_id", "carrier_type", "carrier_id"])
say("\n## 6. Destination data\n")
say(f"- {len(val):,} tap-ins; 0 record an exit stop (the file only has the entry stop)")
say(f"- Tap-ins with an SL-kort: {(val.carrier_type == 'sl_kort').mean():.0%}")

# ---------- alerts ----------
say("\n## 7. Alerts\n")
got = set(events[events.event_name == "alert_received"].device_id)
opened = set(events[events.event_name == "alert_open"].device_id)
say(f"- Devices that ever got an alert: {len(got):,} of {active_devices:,}; "
    f"{len(got & opened):,} of them opened one")
say(f"- Satisfied with alerts (4–5 out of 5): {(survey.sat_disruption_alerts.dropna() >= 4).mean():.0%}")

# ---------- reliability ----------
say("\n## 8. Scanning and payments\n")
scan = events[events.event_name.isin(["sl_kort_scan_success", "sl_kort_scan_failed"])]
scan_rate = scan.groupby("month").event_name.apply(lambda s: (s == "sl_kort_scan_success").mean())
say("- SL-kort scan success by month: " + ", ".join(f"{m.strftime('%b')} {v:.0%}" for m, v in scan_rate.items()))
pay = events[events.event_name.isin(["payment_success", "payment_failed"])]
fail = pay.groupby("month").event_name.apply(lambda s: (s == "payment_failed").mean())
say("- Payment failure rate by month: " + ", ".join(f"{m.strftime('%b')} {v:.1%}" for m, v in fail.items()))
octo_ev = events[events.month == pd.Period("2026-10")]
buyers = octo_ev[octo_ev.event_name == "payment_start"].device_id.nunique()
failed = octo_ev[octo_ev.event_name == "payment_failed"].device_id.nunique()
say(f"- October: {failed:,} of {buyers:,} app buyers ({failed / buyers:.0%}) hit a failed payment")

print("\n".join(out))
