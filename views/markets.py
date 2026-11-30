"""Screen 1 (Markets list) and screen 3 (Market details)."""
from html import escape

import streamlit as st

import common
import logic

markets = common.markets()

# ---------- Market details (shown when a market was clicked) ----------
if st.session_state.market is not None and st.session_state.market in markets.index:
    m = markets.loc[st.session_state.market]
    if st.button("‹ Back"):
        st.session_state.market = None
        st.rerun()
    common.top_bar(m["name"], m["address"])
    same = markets[markets["name"] == m["name"]]          # stores have one row per open day
    st.write(f"**Open:** {logic.week_hours([r for _, r in same.iterrows()])}")
    if m["type"] == "store":
        st.write("**Farm store**, open all year")
    else:
        st.write(f"**Season:** {logic.pretty_date(m['start_date'])} – {logic.pretty_date(m['end_date'])}")
    specific = logic.to_list(m["specific_dates"])
    if specific:
        st.write("**Only on these dates:** " + ", ".join(logic.pretty_date(d) for d in specific))
    closed = logic.to_list(m["closed_dates"])
    if closed:
        st.write("**Closed:** " + ", ".join(logic.pretty_date(d) for d in closed))
    if m["indoor"] == "Y" and m["type"] != "store":
        st.write("**Indoor market** (open in winter)")
    if str(m["notes"]).startswith("Note:"):
        st.info(m["notes"][5:].strip())
    link = {"Y": "Yes", "N": "No"}.get(m["link"], "Not confirmed")
    st.write(f"**Accepts LINK (SNAP):** {link}")

    # What it sells: confirmed products, other things vendors sell, and what it probably has.
    confirmed = logic.to_list(m["products"])
    st.write("**Sells:**" if confirmed else "**Sells:** not confirmed yet.")
    if confirmed:
        common.html(common.pics(m["products"], labels=True))
    extra = logic.to_list(m["also_sells"])
    if extra:
        st.write("**Also:** " + ", ".join(extra))
    maybe = [c for c in ["vegetables", "fruit", "eggs", "meat", "dairy", "honey", "bread"] if c not in confirmed]
    if maybe:
        st.write("**Maybe also:**")
        common.html(common.pics(";".join(maybe), labels=True, maybe=True))
        st.caption("Common at Chicago farmers markets, but not confirmed for this one. "
                   "Vendors change every week, so check the website.")

    has_site = isinstance(m["website"], str) and m["website"].startswith("http")
    c1, c2, c3 = st.columns(3)
    c1.link_button("Directions", logic.directions_url(m["latitude"], m["longitude"]),
                   type="primary", width="stretch")
    if has_site:
        c2.link_button("Website", m["website"], width="stretch")
    saved = m["name"] in st.session_state.favorites
    if c3.button("♥ Saved" if saved else "♡ Save", width="stretch"):
        st.session_state.favorites ^= {m["name"]}   # add or remove
        st.rerun()
    if isinstance(m["source"], str) and m["source"].startswith("http"):
        st.caption(f"[Where this info comes from]({m['source']}). Hours can change; check the website before you go.")
    st.stop()

# ---------- Markets list ----------
common.top_bar("FreshMarkets", "Buy directly from farmers near you")

if markets.empty:
    st.warning("No market has map coordinates yet. In Terminal run `python3 geocode.py`, then restart the site.")
    st.stop()

common.day_picker()

common.near_picker()
within = common.within_picker()

c1, c2 = st.columns([1, 2])
link_only = c1.toggle("Accepts LINK")
cats = c2.multiselect("Sells", ["vegetables", "fruit", "eggs", "meat", "dairy", "honey", "bread"],
                      placeholder="Any products")

found = logic.open_markets(markets, st.session_state.day, common.near_point(), link_only, cats)
if within:
    found = found[found["miles"] <= within]
n = len(found)
st.subheader(f"{n} place{'' if n == 1 else 's'} open {st.session_state.day.strftime('%A')}, nearest first")
if found.empty:
    st.info("Nothing open that day with these filters. Try another day or remove a filter. "
            "In winter, the Farm on Ogden farm store is open Tuesday to Saturday, and indoor "
            "markets are open on Saturdays and Sundays.")

for i, m in found.iterrows():
    with st.container(border=True):
        left, right = st.columns([4, 1])
        heart = " ♥" if m["name"] in st.session_state.favorites else ""
        link = '<span class="fm-tag">LINK</span>' if m["link"] == "Y" else ""
        indoor = ('<span class="fm-tag">Farm store</span>' if m["type"] == "store"
                  else '<span class="fm-tag">Indoor</span>' if m["indoor"] == "Y" else "")
        left.markdown(f"**{escape(m['name'])}**{heart}<br>"
                      f'<span class="fm-meta">{m["miles"]} mi · {m["hours"]}</span> {link}{indoor}'
                      f"{common.market_pics(m)}", unsafe_allow_html=True)
        if right.button("Details", key=f"d{i}"):
            st.session_state.market = i
            st.rerun()

st.caption("Data: City of Chicago 2026 farmers market schedule, market and store websites, and the Chicago "
           "Sun-Times 2026 guide, checked by our team.")
