"""Screen 2: markets as dots on a map."""
import pydeck as pdk
import streamlit as st

import common
import logic

day = st.session_state.day
common.top_bar("Map", "Farmers markets near you")

markets = common.markets()
if markets.empty:
    st.warning("No market has map coordinates yet. In Terminal run `python3 geocode.py`, "
               "then restart the site (Control + C, then `streamlit run app.py`).")
    st.stop()

common.day_picker()
day = st.session_state.day
common.near_picker()
within = common.within_picker()
show = st.radio("Show", [f"Open {day.strftime('%a %b %-d')}", "All markets"],
                horizontal=True, label_visibility="collapsed")
lat, lon = common.near_point()

if show == "All markets":
    found = markets.copy()
    found["miles"] = found.apply(
        lambda m: round(logic.distance_miles(lat, lon, m["latitude"], m["longitude"]), 1), axis=1)
    found["hours"] = (found["day"] + "s " + found["start_time"].apply(logic.pretty_time)
                      + "–" + found["end_time"].apply(logic.pretty_time))
else:
    found = logic.open_markets(markets, day, (lat, lon))
    if found.empty:
        st.info(f"No market is open on {day.strftime('%A, %b %-d')}. Pick another day on the "
                "Markets tab (try a Saturday), or choose **All markets** above.")

if within:
    found = found[found["miles"] <= within]

# Send only the columns the map needs. Empty cells (NaN) in other columns
# can stop the dots from drawing.
points = found.reset_index()[["index", "name", "latitude", "longitude", "hours", "miles"]].astype(
    {"latitude": float, "longitude": float}).fillna("").to_dict("records")

# Zoom so that you and every pin fit on the map.
lats = [float(lat)] + [p["latitude"] for p in points]
lons = [float(lon)] + [p["longitude"] for p in points]
far = max((logic.distance_miles(lat, lon, a, b) for a, b in zip(lats, lons)), default=0)
zoom = 12.5 if far < 1.5 else 11.8 if far < 3 else 11 if far < 6 else 10.3 if far < 10 else 9.6
view = pdk.ViewState(latitude=(min(lats) + max(lats)) / 2, longitude=(min(lons) + max(lons)) / 2, zoom=zoom)

layer = pdk.Layer(
    "ScatterplotLayer", id="markets", data=points,
    get_position="[longitude, latitude]", get_radius=250, radius_min_pixels=8,
    get_fill_color=[78, 61, 47], get_line_color=[255, 255, 255], stroked=True,
    line_width_min_pixels=1, pickable=True)                 # brown dots
you = pdk.Layer(
    "ScatterplotLayer", data=[{"lat": float(lat), "lon": float(lon)}],
    get_position="[lon, lat]", get_radius=200, radius_min_pixels=7,
    get_fill_color=[31, 111, 209])                          # blue = you

event = st.pydeck_chart(
    pdk.Deck(layers=[layer, you], map_style="light",
             initial_view_state=view,
             tooltip={"text": "{name}\n{hours}\n{miles} mi"}),
    on_select="rerun", selection_mode="single-object", key="map")

st.caption(f"{len(points)} markets shown. Blue dot = {common.near_label()}. "
           "Tap a brown dot to see the market below.")

# The market you tapped on the map.
try:
    tapped = event.selection["objects"].get("markets", [])
except (AttributeError, KeyError, TypeError):
    tapped = []
if tapped:
    i = tapped[0]["index"]
    m = found.loc[i]
    with st.container(border=True):
        left, right = st.columns([4, 1])
        link = '<span class="fm-tag">LINK</span>' if m["link"] == "Y" else ""
        left.markdown(f"**{m['name']}**<br><span class=\"fm-meta\">{m['miles']} mi · {m['hours']}</span> {link}"
                      f"{common.market_pics(m)}", unsafe_allow_html=True)
        if right.button("Details", key="map_details"):
            st.session_state.market = i
            st.switch_page("views/markets.py")
