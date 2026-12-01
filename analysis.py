"""Analysis: charts that answer our questions.

Our questions (from Check-in 1): where can Chicagoans buy directly from farmers,
on which day, in which season, how far it is, what they sell, and whether they take LINK.

Run:  python3 analysis.py
It saves the charts to charts/*.png and the numbers + takeaways to charts/takeaways.json.
The website's Analysis page shows them.
"""
import calendar
import json
from datetime import date, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")                    # draw to files, no window
import matplotlib.pyplot as plt
import pandas as pd

import logic

OUT = Path(__file__).parent / "charts"
OUT.mkdir(exist_ok=True)

BROWN, GREEN, TAN, MUTED, INK = "#4e3d2f", "#2f5d3a", "#c9b48c", "#857866", "#2b231c"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.facecolor": "white"})

markets = logic.load_markets()
places = markets.drop_duplicates("name")          # Farm on Ogden has one row per open day
products = logic.load_products()
hoods = pd.read_csv(logic.DATA / "neighborhoods.csv")
results = []


def save(fig, name, title, question, takeaway):
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.png", dpi=160)
    plt.close(fig)
    results.append({"file": f"{name}.png", "title": title, "question": question, "takeaway": takeaway})


def bar_labels(ax, bars):
    for b in bars:
        ax.annotate(f"{int(b.get_height())}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=10, color=INK, xytext=(0, 2), textcoords="offset points")


# 1. Which days ------------------------------------------------------------------
days = logic.DAY_ORDER
summer = markets[markets["indoor"] != "Y"]
winter = markets[markets["indoor"] == "Y"]
s_counts = [int((summer["day"] == d).sum()) for d in days]
w_counts = [int((winter["day"] == d).sum()) for d in days]
fig, ax = plt.subplots(figsize=(8, 4.2))
x = range(len(days))
b1 = ax.bar([i - 0.2 for i in x], s_counts, 0.4, color=GREEN, label="Outdoor (spring–fall)")
b2 = ax.bar([i + 0.2 for i in x], w_counts, 0.4, color=TAN, label="Indoor / year-round")
bar_labels(ax, b1); bar_labels(ax, b2)
ax.set_xticks(list(x), [d[:3] for d in days])
ax.set_xlabel("Day of the week"); ax.set_ylabel("Number of markets")
ax.set_title("Farmers markets by day of the week", color=INK, weight="bold")
ax.legend(frameon=False)
top = days[s_counts.index(max(s_counts))]
save(fig, "1_days", "Farmers markets by day of the week", "On which day can I shop?",
     f"{top} is the biggest market day ({max(s_counts)} outdoor markets); "
     f"Monday has the fewest ({s_counts[0]}), so weekend shoppers have the most choice.")

# 2. Which season ---------------------------------------------------------------
months = [(2026, m) for m in range(4, 13)] + [(2027, m) for m in range(1, 4)]
open_counts = []
for y, m in months:
    first = date(y, m, 1)
    month_days = [first + timedelta(i) for i in range(31) if (first + timedelta(i)).month == m]
    open_counts.append(sum(any(logic.is_open(r, d) for d in month_days) for _, r in places.iterrows()))
labels = [calendar.month_abbr[m] for _, m in months]
fig, ax = plt.subplots(figsize=(8, 4.2))
colors = [GREEN if 5 <= m <= 10 else TAN for _, m in months]
bars = ax.bar(labels, open_counts, color=colors)
bar_labels(ax, bars)
ax.set_xlabel("Month (Apr 2026 – Mar 2027)"); ax.set_ylabel("Markets open at least once")
ax.set_title("How many markets are open each month", color=INK, weight="bold")
peak = labels[open_counts.index(max(open_counts))]
save(fig, "2_months", "How many markets are open each month", "In which season can I shop?",
     f"Markets peak in {peak} ({max(open_counts)} open) and drop to {open_counts[8]} in December–March, "
     "when only indoor markets and the Farm on Ogden store stay open.")

# 3. How far --------------------------------------------------------------------
def nearest(day):
    out = []
    for _, h in hoods.iterrows():
        o = logic.open_markets(markets, day, (h["latitude"], h["longitude"]))
        out.append(o["miles"].min() if not o.empty else float("nan"))
    return out
sat_summer, sat_winter = date(2026, 6, 13), date(2026, 12, 12)
near_s, near_w = nearest(sat_summer), nearest(sat_winter)
order = sorted(range(len(hoods)), key=lambda i: near_w[i])
fig, ax = plt.subplots(figsize=(8, 4.6))
y = range(len(order))
ax.barh([i + 0.2 for i in y], [near_s[i] for i in order], 0.4, color=GREEN, label="Summer Saturday (Jun 13)")
ax.barh([i - 0.2 for i in y], [near_w[i] for i in order], 0.4, color=TAN, label="Winter Saturday (Dec 12)")
ax.set_yticks(list(y), [hoods["name"][i] for i in order])
ax.set_xlabel("Miles to the nearest open market"); ax.set_ylabel("Neighborhood")
ax.set_title("How far is the nearest open market?", color=INK, weight="bold")
ax.legend(frameon=False, loc="lower right")
avg_s, avg_w = pd.Series(near_s).mean(), pd.Series(near_w).mean()
save(fig, "3_distance", "How far is the nearest open market?", "How far do I have to go?",
     f"On a summer Saturday the nearest market is {avg_s:.1f} miles away on average; "
     f"in winter it is {avg_w:.1f} miles, so in winter you usually need transit.")

# 4. LINK -----------------------------------------------------------------------
link = places["link"].map({"Y": "Accepts LINK", "N": "No LINK"}).fillna("Not confirmed")
link_counts = link.value_counts().reindex(["Accepts LINK", "Not confirmed", "No LINK"]).fillna(0).astype(int)
fig, ax = plt.subplots(figsize=(7, 3.8))
bars = ax.bar(link_counts.index, link_counts.values, color=[GREEN, TAN, MUTED])
bar_labels(ax, bars)
ax.set_xlabel("LINK (SNAP) status"); ax.set_ylabel("Number of markets")
ax.set_title("Do markets accept LINK (SNAP)?", color=INK, weight="bold")
pct = round(100 * link_counts["Accepts LINK"] / len(places))
save(fig, "4_link", "Do markets accept LINK (SNAP)?", "Can people using SNAP shop there?",
     f"{pct}% of markets ({link_counts['Accepts LINK']} of {len(places)}) accept LINK, and many "
     "double it with Link Up Illinois, so farmers markets are an option for SNAP shoppers too.")

# 5. What they sell -------------------------------------------------------------
cats = ["vegetables", "fruit", "eggs", "meat", "dairy", "honey", "bread"]
known = places[places["products"] != ""]
cat_counts = [int(known["products"].str.contains(c).sum()) for c in cats]
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar([c.capitalize() for c in cats], cat_counts, color=GREEN)
bar_labels(ax, bars)
ax.set_xlabel("Product type"); ax.set_ylabel(f"Markets (of {len(known)} with confirmed products)")
ax.set_title("What do markets sell?", color=INK, weight="bold")
save(fig, "5_products", "What do markets sell?", "What can I buy there?",
     f"Vegetables are the most common ({cat_counts[0]} of {len(known)} markets), followed by "
     f"meat ({cat_counts[3]}) and dairy ({cat_counts[4]}). {len(places) - len(known)} markets "
     "don't publish what they sell, which is a limit of our data.")

# 6. Seasonal food --------------------------------------------------------------
produce = products[products["category"] != "eggs"]
per_month = [int(produce["months"].apply(lambda ms: m in ms).sum()) for m in range(1, 13)]
fig, ax = plt.subplots(figsize=(8, 4.2))
bars = ax.bar([calendar.month_abbr[m] for m in range(1, 13)], per_month,
              color=[GREEN if v >= 20 else TAN for v in per_month])
bar_labels(ax, bars)
ax.set_xlabel("Month"); ax.set_ylabel("Fruits and vegetables in season")
ax.set_title("Illinois fruits and vegetables in season by month", color=INK, weight="bold")
best = calendar.month_name[per_month.index(max(per_month)) + 1]
save(fig, "6_seasonal", "Illinois fruits and vegetables in season by month", "What is in season when?",
     f"{best} has the most local produce in season ({max(per_month)} of {len(produce)} foods); "
     f"in January only {per_month[0]} stored crops (like potatoes, onions and squash) are available, "
     f"and March has {per_month[2]}, the hardest month to eat local.")

(OUT / "takeaways.json").write_text(json.dumps(results, indent=2))
print(json.dumps(results, indent=2))
