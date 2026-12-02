"""FreshMarkets logic: plain pandas functions, no Streamlit.

Keeping the logic here (separate from the screens) makes it easy to test
and to explain: each function does one job.
"""
import math
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"   # works no matter where you run the app from

# Words in an ingredient name -> the product category markets list.
INGREDIENT_WORDS = {
    "dairy": ["cheese", "parmesan", "milk", "yogurt", "butter", "cream"],
    "meat": ["beef", "chicken", "pork", "lamb", "sausage", "meat"],
    "eggs": ["egg"],
    "honey": ["honey"],
    "bread": ["bread", "toast"],
    "fruit": ["strawberr", "apple", "berry", "berries", "peach", "pear", "cherr", "plum", "melon",
              "banana", "grape", "nectarine"],
    "vegetables": ["beet", "dill", "parsley", "spinach", "lettuce", "carrot", "pea", "asparagus", "radish", "onion",
                   "garlic", "kale", "tomato", "potato", "mint", "squash", "cabbage", "bean",
                   "pepper", "broccoli", "cauliflower", "corn", "cucumber", "eggplant", "herb",
                   "basil", "leek", "okra", "pumpkin", "rhubarb", "turnip", "zucchini",
                   "artichoke", "horseradish", "greens", "collard"],
}


def to_list(text):
    """'2026-06-13;2026-06-27' -> ['2026-06-13', '2026-06-27']; empty -> []"""
    if pd.isna(text) or str(text).strip() == "":
        return []
    return [t.strip() for t in str(text).split(";") if t.strip()]


def load_markets(path=DATA / "markets.csv"):
    """Read the market list (made by geocode.py from data/markets_2026_raw.csv).

    Markets without coordinates can't go on the map or get a distance,
    so they are left out until geocode.py (or a person) fills them in.
    """
    df = pd.read_csv(path)
    df = df.dropna(subset=["latitude", "longitude"]).reset_index(drop=True)
    df["products"] = df["products"].fillna("")
    if "also_sells" in df:
        df["also_sells"] = df["also_sells"].fillna("")
    df["notes"] = df.get("notes", pd.Series("", index=df.index)).fillna("")
    for col in ["specific_dates", "closed_dates", "notes", "source", "indoor", "website", "also_sells"]:
        if col not in df:
            df[col] = ""
    df["type"] = df["type"].fillna("market") if "type" in df else "market"
    return df


def load_products(path=DATA / "products.csv"):
    """Read the product table. 'months' like '5;6' becomes a list of numbers [5, 6]."""
    df = pd.read_csv(path)
    df["months"] = df["months"].astype(str).apply(lambda s: [int(m) for m in s.split(";")])
    return df


def distance_miles(lat1, lon1, lat2, lon2):
    """Straight-line distance between two points on Earth (haversine formula), in miles."""
    r = 3958.8  # Earth's radius in miles
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def is_open(m, day):
    """Is market row `m` open on `day`?

    1. Closed dates (like July 4) always win.
    2. If the market only runs on specific dates, `day` must be one of them.
    3. Otherwise: right day of the week AND inside the season.
    """
    d = day.isoformat()
    if d in to_list(m["closed_dates"]):
        return False
    specific = to_list(m["specific_dates"])
    if specific:
        return d in specific
    if m["day"] != day.strftime("%A"):
        return False
    if pd.isna(m["start_date"]) or pd.isna(m["end_date"]):
        return True
    return pd.to_datetime(m["start_date"]).date() <= day <= pd.to_datetime(m["end_date"]).date()


def pretty_time(t):
    """'15:00' -> '3 PM', '14:30' -> '2:30 PM'."""
    if pd.isna(t):
        return "?"
    t = str(t)
    if "M" in t.upper():          # already like '4:00 PM'
        return t
    h, m = (int(x) for x in t.split(":")[:2])
    suffix = "AM" if h < 12 else "PM"
    h12 = h % 12 or 12
    return f"{h12} {suffix}" if m == 0 else f"{h12}:{m:02d} {suffix}"


DAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def week_hours(rows):
    """All the open days of one market or store, grouped: 'Tue–Fri 11 AM–6 PM, Sat 9 AM–3 PM'."""
    rows = sorted(rows, key=lambda r: DAY_ORDER.index(r["day"]))
    if len(rows) == 7 and len({(r["start_time"], r["end_time"]) for r in rows}) == 1:
        return f"Every day, {pretty_time(rows[0]['start_time'])}–{pretty_time(rows[0]['end_time'])}"
    groups = []                                   # [ [first day, last day, hours], ... ]
    for r in rows:
        hours = f"{pretty_time(r['start_time'])}–{pretty_time(r['end_time'])}"
        i = DAY_ORDER.index(r["day"])
        if groups and groups[-1][2] == hours and DAY_ORDER.index(groups[-1][1]) == i - 1:
            groups[-1][1] = r["day"]
        else:
            groups.append([r["day"], r["day"], hours])
    return ", ".join((f"{a[:3]}–{b[:3]}" if a != b else (a + "s" if len(rows) == 1 else a[:3])) + f" {h}"
                     for a, b, h in groups)


def pretty_date(d):
    """'2026-05-16' -> 'May 16'."""
    return "?" if pd.isna(d) else pd.to_datetime(d).strftime("%b %-d")


def open_markets(markets, day, near, link_only=False, categories=None):
    """Markets open on `day`, sorted by distance from `near` (lat, lon)."""
    df = markets[markets.apply(lambda m: is_open(m, day), axis=1)]
    if link_only:
        df = df[df["link"] == "Y"]
    for cat in categories or []:
        df = df[df["products"].str.contains(cat)]
    df = df.copy()
    df["miles"] = df.apply(
        lambda m: round(distance_miles(near[0], near[1], m["latitude"], m["longitude"]), 1), axis=1)
    df["hours"] = df["start_time"].apply(pretty_time) + "–" + df["end_time"].apply(pretty_time)
    return df.sort_values("miles")


def products_in_season(products, month):
    """Products whose season includes this month (1 = January)."""
    return products[products["months"].apply(lambda ms: month in ms)]


def parse_vitamins(text):
    """'Vitamin C:65;Folate:6' -> [('Vitamin C', 65), ('Folate', 6)]"""
    out = []
    for part in str(text).split(";"):
        name, pct = part.split(":")
        out.append((name, int(pct)))
    return out


def load_meals(path=DATA / "meals.csv"):
    """meals.csv -> {meal name: {"time":..., "ingredients":[...], "steps":[...]}}"""
    df = pd.read_csv(path)
    return {r["name"]: {"time": r["time"], "ingredients": to_list(r["ingredients"]),
                        "steps": str(r["steps"]).split("|")} for _, r in df.iterrows()}


def months_text(months):
    """[5, 6] -> 'May – June';  1..12 -> 'All year';  [5, 10, 11, 12, 1, 2] -> 'May, Oct – Feb'."""
    import calendar
    ms = set(months)
    if len(ms) == 12:
        return "All year"
    runs = []
    for m in sorted(ms):
        if (m - 2) % 12 + 1 in ms:               # the month before is also in season
            continue
        run = [m]
        while run[-1] % 12 + 1 in ms:
            run.append(run[-1] % 12 + 1)
        runs.append(run)
    full = len(runs) == 1 and len(runs[0]) <= 2
    name = calendar.month_name if full else calendar.month_abbr
    return ", ".join(name[r[0]] if len(r) == 1 else f"{name[r[0]]} – {name[r[-1]]}" for r in runs)


HEALTH = {
    "Vitamin C": "Vitamin C helps your immune system, heals cuts and helps you absorb iron.",
    "Vitamin A": "Vitamin A keeps your eyes (especially night vision), skin and immune system healthy.",
    "Vitamin K": "Vitamin K helps your blood clot and keeps bones strong.",
    "Folate": "Folate helps your body make new cells; it's especially important before and during pregnancy.",
    "Potassium": "Potassium helps your heart and muscles work and keeps blood pressure in check.",
    "Selenium": "Selenium protects your cells and supports your thyroid.",
    "Vitamin B12": "Vitamin B12 keeps your nerves and blood cells healthy and gives you energy.",
}


def health_points(product):
    """Short 'what it does for you' lines from the product's numbers."""
    points = []
    if product["kcal"] < 50:
        points.append(f"Low in calories: only {product['kcal']} kcal per 100 g.")
    if product["fiber_g"] >= 2.5:
        points.append(f"Good fiber ({product['fiber_g']} g per 100 g) for digestion and feeling full.")
    if product["protein_g"] >= 5:
        points.append(f"High in protein for a {'food' if product['category'] == 'eggs' else 'plant'}: "
                      f"{product['protein_g']} g per 100 g.")
    for name, pct in parse_vitamins(product["vitamins"]):
        if pct >= 10 and name in HEALTH:
            points.append(f"{pct}% of your daily {name[0].lower() + name[1:]}. {HEALTH[name]}")
    return points


def markets_selling(markets, category, month, year=2026):
    """How many markets are open sometime in this month and list this product type."""
    if markets.empty:
        return 0
    first = date(year if month >= 4 else year + 1, month, 1)
    days = [first + timedelta(days=i) for i in range(31) if (first + timedelta(days=i)).month == month]
    sells = markets[markets["products"].str.contains(category)]
    return int(sum(any(is_open(m, d) for d in days) for _, m in sells.iterrows()))


def category_for(ingredient):
    """Guess which market category sells an ingredient, or None if markets don't."""
    word = ingredient.lower()
    # The longest matching word wins, so "eggplant" is a vegetable, not "egg".
    best, best_len = None, 0
    for category, words in INGREDIENT_WORDS.items():
        for w in words:
            if w in word and len(w) > best_len:
                best, best_len = category, len(w)
    return best


def where_to_buy(ingredient, markets_open):
    """Nearest open market for an ingredient.

    Returns (market_row, confirmed):
      confirmed=True  -> the market's product list includes this category
      confirmed=False -> no listed match, but this market's products aren't listed yet
      (None, False)   -> markets don't sell this, or nothing is open
    """
    cat = category_for(ingredient)
    if cat is None or markets_open.empty:
        return None, False
    match = markets_open[markets_open["products"].str.contains(cat)]
    if not match.empty:
        return match.iloc[0], True
    unknown = markets_open[markets_open["products"] == ""]
    if not unknown.empty:
        return unknown.iloc[0], False
    return None, False


def next_days(n=7, start=None):
    """The next n dates starting today, for the week strip."""
    start = start or date.today()
    return [start + timedelta(days=i) for i in range(n)]


def directions_url(lat, lon):
    """Google Maps directions link to a market."""
    return f"https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"


# ---------- My recipes ----------
# Saved online in Supabase (a free database) when the keys are set up,
# otherwise in a small JSON file on your computer.
import json

import requests

RECIPES_FILE = DATA / "my_recipes.json"


def _db_headers(db):
    """Works with both kinds of Supabase key: the older 'anon' key (starts with eyJ)
    and the newer 'sb_publishable_...' key (sent only as apikey)."""
    headers = {"apikey": db["key"], "Content-Type": "application/json"}
    if db["key"].startswith("eyJ"):
        headers["Authorization"] = f"Bearer {db['key']}"
    return headers


def load_recipes(db=None):
    """{recipe name: {"time":..., "ingredients":[...], "steps":[...]}}

    db = {"url": ..., "key": ...} reads the Supabase table "recipes" (columns: name, data).
    """
    if db:
        res = requests.get(f"{db['url']}/rest/v1/recipes?select=name,data",
                           headers=_db_headers(db), timeout=15)
        res.raise_for_status()
        rows = res.json()
        return {r["name"]: r["data"] for r in rows}
    try:
        return json.loads(RECIPES_FILE.read_text())
    except (FileNotFoundError, ValueError):
        return {}


def save_recipes(recipes, db=None):
    """Save all recipes (replaces what was saved before)."""
    if db:
        h = _db_headers(db)
        requests.delete(f"{db['url']}/rest/v1/recipes?name=not.is.null", headers=h, timeout=15).raise_for_status()
        rows = [{"name": n, "data": r} for n, r in recipes.items()]
        if rows:
            requests.post(f"{db['url']}/rest/v1/recipes", headers=h, json=rows, timeout=15).raise_for_status()
        return
    RECIPES_FILE.write_text(json.dumps(recipes, indent=2, ensure_ascii=False))


# ---------- Feedback from real users ----------
FEEDBACK_FILE = DATA / "feedback.csv"


def save_feedback(row, db=None):
    """row = {"name":..., "rating": 1-5, "used_for":..., "liked":..., "improve":...}"""
    if db:
        requests.post(f"{db['url']}/rest/v1/feedback", headers=_db_headers(db),
                      json=row, timeout=15).raise_for_status()
        return
    df = pd.DataFrame([row])
    df.to_csv(FEEDBACK_FILE, mode="a", header=not FEEDBACK_FILE.exists(), index=False)
