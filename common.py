"""Things every screen shares: data loading, the green top bar, food pictures, saved choices."""
from html import escape

import pandas as pd
import streamlit as st

import art
import logic


@st.cache_data
def _markets(changed):
    return logic.load_markets()


def markets():
    # Passing the file's last-changed time means that after you run geocode.py
    # the site loads the new file instead of an old saved copy.
    return _markets((logic.DATA / "markets.csv").stat().st_mtime)


@st.cache_data
def products():
    return logic.load_products()


@st.cache_data
def meals():
    return logic.load_meals()


@st.cache_data
def neighborhoods():
    return pd.read_csv(logic.DATA / "neighborhoods.csv").set_index("name")


@st.cache_data
def markets_selling(category, month, changed):
    return logic.markets_selling(markets(), category, month)


# Colors from our Check-in 3 design, for the food pictures and small tags.
STYLE = """
<style>
.fm-pics{display:flex;gap:6px;margin:6px 0 2px;flex-wrap:wrap}
.fm-pic{width:38px;height:38px;border-radius:10px;background:#f1eadc;display:flex;align-items:center;justify-content:center}
.fm-pic.lab{width:62px;height:62px;flex-direction:column;gap:1px}
.fm-pic.lab em{font-style:normal;font-size:.62rem;color:#857866;text-align:center;line-height:1.05}
.fm-pic.maybe{opacity:.45}
.fm-tag{display:inline-block;background:#ece3d3;color:#4e3d2f;border-radius:6px;padding:0 6px;font-size:.75rem;font-weight:700;margin-left:4px}
.fm-meta{color:#857866;font-size:.85rem}
.fm-img{height:84px;border-radius:12px;background:#f1eadc;display:flex;align-items:center;justify-content:center}
.fm-hero{height:180px;border-radius:16px;background:#f1eadc;display:flex;align-items:center;justify-content:center;margin-bottom:8px}
</style>
"""


def style():
    st.markdown(STYLE, unsafe_allow_html=True)


def html(text):
    st.markdown(text, unsafe_allow_html=True)


def top_bar(title, subtitle=""):
    """The green bar at the top of each screen (the only green in the app)."""
    sub = f'<div style="font-size:0.9rem;opacity:.85">{escape(subtitle)}</div>' if subtitle else ""
    st.markdown(
        f'<div style="background:#2f5d3a;color:#fff;padding:16px 18px;border-radius:14px;'
        f'margin-bottom:14px"><div style="font-size:1.5rem;font-weight:800">{escape(title)}</div>{sub}</div>',
        unsafe_allow_html=True)


def setup_state():
    """Choices remembered while you move between screens."""
    st.session_state.setdefault("near", "South Loop")
    st.session_state.setdefault("day", logic.next_days()[0])
    st.session_state.setdefault("favorites", set())
    st.session_state.setdefault("market", None)    # row number of the market whose details are open
    st.session_state.setdefault("product", None)   # product whose page is open
    # My recipes: saved online (Supabase) if set up, otherwise in data/my_recipes.json.
    if "recipes" not in st.session_state:
        try:
            db = database()
            recipes = logic.load_recipes(db)
            if db and not recipes:                 # new empty database: start with our example
                recipes = logic.load_recipes()
                logic.save_recipes(recipes, db)
            st.session_state.recipes = recipes
        except Exception:                          # no internet or wrong keys: use the file
            st.session_state.recipes = logic.load_recipes()


def database():
    """Supabase keys from .streamlit/secrets.toml (or the app's Secrets online), or None."""
    try:
        return {"url": st.secrets["SUPABASE_URL"].rstrip("/"), "key": st.secrets["SUPABASE_KEY"]}
    except Exception:                              # no secrets file: not set up yet
        return None


def save_recipes():
    try:
        logic.save_recipes(st.session_state.recipes, database())
    except Exception:
        st.error("Couldn't save to the online database. Saved on this computer instead.")
        logic.save_recipes(st.session_state.recipes)


def day_picker():
    """Week strip + calendar. The chosen day is remembered on every tab."""
    days = logic.next_days()
    day = st.session_state.day
    in_week = day in days
    chosen = st.radio("Day", days, horizontal=True, label_visibility="collapsed",
                      format_func=lambda d: d.strftime("%a %-d"),
                      index=days.index(day) if in_week else None)
    # Outdoor markets close for winter, so let people look further ahead too.
    other = st.date_input("Or pick another date", value=None if in_week else day)
    new = other if other is not None and other != day else chosen
    if new is not None and new != day:
        st.session_state.day = new
        st.rerun()


MY_LOCATION = "My current location"


def near_picker():
    """Where you are: use your real location (the browser asks "Allow location?") or pick a neighborhood."""
    modes = ["Use my location", "Choose a neighborhood"]
    mode = st.radio("Where are you?", modes, horizontal=True,
                    index=0 if st.session_state.near == MY_LOCATION else 1)
    if mode == "Choose a neighborhood":
        names = list(neighborhoods().index)
        current = st.session_state.near if st.session_state.near in names else "South Loop"
        st.session_state.near = st.selectbox("Neighborhood", names, index=names.index(current))
        return
    st.session_state.near = MY_LOCATION
    try:
        from streamlit_geolocation import streamlit_geolocation
    except ImportError:
        st.warning("To use your location, run `pip3 install streamlit-geolocation` in Terminal "
                   "and restart the site.")
        return
    left, right = st.columns([1, 8])
    with left:
        loc = streamlit_geolocation()              # a location button; the browser asks "Allow location?"
    if loc and loc.get("latitude"):
        st.session_state.my_location = (loc["latitude"], loc["longitude"])
    if st.session_state.get("my_location"):
        right.markdown("**Using your location.** Tap the button again to update it.")
    else:
        right.markdown("**Tap the location button** and click *Allow*. Until then we use the South Loop.")


def near_point():
    """(latitude, longitude) of where you are."""
    if st.session_state.near == MY_LOCATION:
        if st.session_state.get("my_location"):
            return st.session_state.my_location
        row = neighborhoods().loc["South Loop"]
    else:
        row = neighborhoods().loc[st.session_state.near]
    return row["latitude"], row["longitude"]


def near_label():
    return "you" if st.session_state.near == MY_LOCATION else st.session_state.near


def within_picker():
    """Only show markets this close (miles), or any distance."""
    return st.selectbox("Within", [None, 1, 2, 3, 5, 10],
                        format_func=lambda d: "Any distance" if d is None else f"{d} miles")


def pics(products_text, labels=False, maybe=False, after=""):
    """'vegetables;eggs' -> a row of our drawn food pictures (with names if labels=True).

    maybe=True shows them faded (not confirmed). `after` is extra HTML at the end of the row.
    """
    out = []
    for cat in logic.to_list(products_text):
        if cat not in art.CATEGORY_PICS:
            continue
        pic, name = art.CATEGORY_PICS[cat]
        faded = " maybe" if maybe else ""
        if labels:
            out.append(f'<span class="fm-pic lab{faded}">{art.ic(pic, 30)}<em>{name}</em></span>')
        else:
            out.append(f'<span class="fm-pic{faded}">{art.ic(pic, 26)}</span>')
    return f'<div class="fm-pics">{"".join(out)}{after}</div>' if out else ""


LIKELY = "vegetables;fruit;eggs;bread"   # what most Chicago farmers markets have


def market_pics(m):
    """Pictures for a market card: confirmed products, or the usual ones faded."""
    if m["products"]:
        return pics(m["products"])
    return pics(LIKELY, maybe=True, after='<span class="fm-meta" style="align-self:center">likely, not confirmed</span>')
