"""Screen 4 (Seasonal food) and screens 5-6 (Product page)."""
import calendar
from datetime import date

import streamlit as st

import art
import common
import logic

products = common.products()
meals = common.meals()

# ---------- Product page (shown when a product was clicked) ----------
if st.session_state.product:
    p = products[products["name"] == st.session_state.product].iloc[0]
    if st.button("‹ Back"):
        st.session_state.product = None
        st.rerun()
    common.top_bar(p["name"], f"In season: {logic.months_text(p['months'])}")

    common.html(f'<div class="fm-hero">{art.ic(p["pic"], 130)}</div>')
    st.write(p["description"])
    if isinstance(p["info_url"], str) and p["info_url"].startswith("http"):
        st.markdown(f"[How to choose and store it (Illinois Extension)]({p['info_url']})")

    st.markdown("#### Nutrition per 100 g")
    c = st.columns(4)
    c[0].metric("Calories", f"{p['kcal']:g} kcal")
    c[1].metric("Protein", f"{p['protein_g']:g} g")
    c[2].metric("Fiber", f"{p['fiber_g']:g} g")
    c[3].metric("Sugar", f"{p['sugar_g']:g} g")

    st.markdown("#### Vitamins & minerals")
    for name, pct in logic.parse_vitamins(p["vitamins"]):
        st.progress(min(pct, 100) / 100, text=f"{name}: {pct}% of daily value")
    st.caption("Nutrition: USDA FoodData Central (SR Legacy, raw). Season: University of Illinois Extension.")

    st.markdown("#### Why it's healthy")
    st.write(p["why_healthy"])
    for point in logic.health_points(p):
        st.markdown(f"- {point}")

    st.markdown("#### Meals to cook")
    for name in logic.to_list(p["meals"]):
        meal = meals[name]
        with st.container(border=True):
            left, right = st.columns([4, 1])
            left.markdown(f"**{name}**  \n{meal['time']} · {', '.join(meal['ingredients'])}")
            saved = name in st.session_state.recipes
            if right.button("✓ Saved" if saved else "+ Save", key=name):
                st.session_state.recipes[name] = dict(meal)
                common.save_recipes()
                st.toast(f"Saved to My recipes: {name}")
                st.rerun()
            with st.expander("Cooking instructions"):
                for n, step in enumerate(meal["steps"], 1):
                    st.markdown(f"{n}. {step}")

    st.markdown(f"#### Where to buy it {st.session_state.day.strftime('%A')}")
    open_all = logic.open_markets(common.markets(), st.session_state.day, common.near_point())
    sells = open_all[open_all["products"].str.contains(p["category"])]
    unknown = open_all[open_all["products"] == ""]
    if sells.empty and unknown.empty:
        st.write("No market is open that day. Try another day on the Markets tab.")
    for _, m in sells.head(3).iterrows():
        st.write(f"{m['name']} · {m['miles']} mi")
    if sells.empty and not unknown.empty:
        st.write("Open markets nearby (their products aren't confirmed, so ask at the market):")
        for _, m in unknown.head(3).iterrows():
            st.write(f"{m['name']} · {m['miles']} mi")
    st.stop()

# ---------- Seasonal food ----------
month = st.session_state.day.month if isinstance(st.session_state.day, date) else date.today().month
common.top_bar("Seasonal food", f"{calendar.month_name[month]} in Illinois")

view = st.radio("Show", ["In season", "All foods"], horizontal=True, label_visibility="collapsed")
month = st.selectbox("Month", range(1, 13), index=month - 1, format_func=lambda m: calendar.month_name[m])
shown = logic.products_in_season(products, month) if view == "In season" else products
changed = (logic.DATA / "markets.csv").stat().st_mtime

if shown.empty:
    st.info("No products in our list are in season this month.")
for i, p in shown.iterrows():
    with st.container(border=True):
        pic, text, btn = st.columns([1, 4, 1])
        pic.markdown(f'<div class="fm-img">{art.ic(p["pic"], 58)}</div>', unsafe_allow_html=True)
        main_vit = ", ".join(v[0][0].lower() + v[0][1:] for v in logic.parse_vitamins(p["vitamins"])[:2])
        n = common.markets_selling(p["category"], month, changed)
        where = f" · {n} market{'' if n == 1 else 's'}" if n else ""
        text.markdown(f"**{p['name']}**  \n{p['description']}  \n"
                      f"`{p['kcal']:g} kcal · {main_vit}`  \n"
                      f'<span class="fm-meta">{logic.months_text(p["months"])}{where}</span>',
                      unsafe_allow_html=True)
        if btn.button("Open", key=f"p{i}"):
            st.session_state.product = p["name"]
            st.rerun()
