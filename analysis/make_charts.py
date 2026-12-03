"""
Charts for the README and docs.

Usage:
    python3 analysis/make_charts.py "path/to/SL case data pack" images
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

folder = sys.argv[1] if len(sys.argv) > 1 else "data"
out = sys.argv[2] if len(sys.argv) > 2 else "images"

plt.rcParams.update({
    "font.family": "Inter", "font.size": 11, "axes.spines.top": False,
    "axes.spines.right": False, "axes.edgecolor": "#8C8C8C", "axes.labelcolor": "#333333",
    "xtick.color": "#595959", "ytick.color": "#595959", "figure.dpi": 150,
})
INK, MUTED = "#1E1E1E", "#757575"
GREEN, RED, YELLOW, BLUE = "#2E9E5B", "#D9452B", "#E0A100", "#2F74C0"

events = pd.read_csv(f"{folder}/app_events.csv",
                     usecols=["event_time", "device_id", "event_name"], parse_dates=["event_time"])
events["week"] = events.event_time.dt.to_period("W").dt.start_time

# ---------- 1. Feature matrix with real S/T ----------
survey = pd.read_csv(f"{folder}/survey.csv")
active = events.device_id.nunique()
features = [  # name, event, survey item, strategic importance (team judgement, 0–1)
    ("Show ticket", "ticket_show", "sat_show_ticket", 0.92),
    ("Saved-stop\ndepartures", "departures_view", "sat_departures", 0.80),
    ("Buy ticket", "payment_success", "sat_buy_ticket", 0.90),
    ("Disruption\nalerts", "alert_open", "sat_disruption_alerts", 0.60),
    ("Journey\nsearch", "journey_search", "sat_journey_search", 0.80),
    ("Live map", "live_map_open", "sat_live_map", 0.30),
    ("SL-kort\nscan", "sl_kort_scan_start", "sat_slkort_scan", 0.70),
]
fig, ax = plt.subplots(figsize=(8, 6))
from matplotlib.patches import Rectangle  # noqa: E402
for x0, y0, w, h, c in [(0.5, 20, 0.65, 30, "#E8F5EC"), (0.5, 0, 0.65, 20, "#FCEBE8"),
                         (0, 20, 0.5, 30, "#EAF2FB"), (0, 0, 0.5, 20, "#FFF6DD")]:
    ax.add_patch(Rectangle((x0, y0), w, h, color=c, zorder=0, lw=0))
for txt, x, y in [("Over-performing", 0.02, 48.5), ("Core", 0.52, 48.5),
                  ("Project features", 0.02, 18.5), ("Liability", 0.52, 18.5)]:
    ax.text(x, y, txt, fontsize=12, fontweight="bold", color=INK, va="top")
ax.axhline(20, color=INK, lw=1, ls="--")
ax.text(0.02, 20.6, "S/T 20% cut-off (our choice)", fontsize=9, color=MUTED)
ax.axvline(0.5, color="#BDBDBD", lw=1)
for name, ev, col, x in features:
    used = events[events.event_name == ev]
    a = used.device_id.nunique() / active
    r = (used.groupby("device_id").week.nunique() >= 4).mean()
    s = (survey[col].dropna() >= 4).mean()
    st = a * r * s * 100
    color = GREEN if st >= 20 and x >= 0.5 else RED if x >= 0.5 else YELLOW
    ax.scatter(x, st, s=180, color=color, edgecolor="white", linewidth=2, zorder=3)
    ax.annotate(f"{name}\n{st:.1f}%", (x, st), xytext=(10, 0), textcoords="offset points",
                va="center", fontsize=9.5, color=INK)
ax.set_xlim(0, 1.15)
ax.set_ylim(-1, 50)
ax.set_xticks([0.05, 0.95])
ax.set_xticklabels(["lower", "higher"])
ax.set_xlabel("Strategic importance (team judgement)")
ax.set_ylabel("S/T = A × R × S (%)")
ax.set_title("Feature matrix with real S/T", loc="left", fontsize=14, fontweight="bold", color=INK)
fig.text(0.01, 0.01, "Source: app_events (May–Oct 2026), survey (Oct 2026)", fontsize=8, color=MUTED)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(f"{out}/feature-matrix.png")
plt.close(fig)

# ---------- 2. Weekly departures use ----------
weeks = events[(events.week >= "2026-05-04") & (events.week <= "2026-10-26")]
share = (weeks[weeks.event_name == "departures_view"].groupby("week").device_id.nunique()
         / weeks.groupby("week").device_id.nunique() * 100)
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(share.index, share.values, color=BLUE, lw=2, marker="o", ms=3)
redesign = pd.Timestamp("2026-06-09")
ax.axvline(redesign, color=RED, lw=1, ls="--")
ax.text(redesign, 88, "  6.0 redesign (9 June)", color=RED, fontsize=9)
ax.annotate(f"{share.iloc[0]:.0f}%", (share.index[0], share.iloc[0]), xytext=(0, 8),
            textcoords="offset points", ha="left", fontsize=9)
low_week = share.idxmin()
ax.annotate(f"{share.min():.0f}%", (low_week, share.min()), xytext=(6, -12),
            textcoords="offset points", fontsize=9)
ax.annotate(f"{share.iloc[-1]:.0f}%", (share.index[-1], share.iloc[-1]), xytext=(4, 6),
            textcoords="offset points", fontsize=9)
ax.set_ylim(0, 100)
import matplotlib.dates as mdates  # noqa: E402
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.set_ylabel("% of weekly active devices")
ax.set_title("Weekly departures use fell after the redesign and has not recovered",
             loc="left", fontsize=13, fontweight="bold", color=INK)
fig.text(0.01, 0.01, "Source: app_events (departures_view), weekly", fontsize=8, color=MUTED)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(f"{out}/weekly-departures.png")
plt.close(fig)

# ---------- 3. Selling costs ----------
purchases = pd.read_csv(f"{folder}/purchases.csv", usecols=["channel", "amount_sek"])
costs = pd.read_csv(f"{folder}/channel_costs.csv").set_index("channel")
revenue = purchases.groupby("channel").amount_sek.sum()
cost = revenue * revenue.index.map(costs.cost_pct_of_revenue / 100)
tbl = pd.DataFrame({"money": revenue / revenue.sum() * 100, "cost": cost / cost.sum() * 100})
tbl = tbl.sort_values("cost")
labels = [c.replace(" (SL-kort)", "\n(shops, SL-kort)") for c in tbl.index]
fig, ax = plt.subplots(figsize=(8, 4.2))
y = range(len(tbl))
ax.barh([i + 0.2 for i in y], tbl.money, height=0.38, color="#BDBDBD", label="Share of ticket money")
ax.barh([i - 0.2 for i in y], tbl.cost, height=0.38, color=RED, label="Share of per-sale selling cost")
for i, (m, c) in enumerate(zip(tbl.money, tbl.cost)):
    ax.text(m + 1, i + 0.2, f"{m:.0f}%", va="center", fontsize=9, color=MUTED)
    ax.text(c + 1, i - 0.2, f"{c:.0f}%", va="center", fontsize=9, color=INK)
ax.set_yticks(list(y))
ax.set_yticklabels(labels)
ax.set_xlim(0, 95)
ax.set_xlabel("%")
ax.legend(frameon=False, loc="lower right", fontsize=9)
ax.set_title("Shops bring in 36% of ticket money but 80% of per-sale costs",
             loc="left", fontsize=13, fontweight="bold", color=INK)
fig.text(0.01, 0.01, "Source: purchases (sample) × channel_costs (% of revenue). Fixed costs left out.",
         fontsize=8, color=MUTED)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(f"{out}/selling-costs.png")
plt.close(fig)
print("saved 3 charts to", out)
