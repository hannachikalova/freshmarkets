"""Screen 7: My recipes. Type in your own recipes and see where to buy each ingredient."""
import streamlit as st

import common
import logic

common.top_bar("My recipes")
recipes = st.session_state.recipes

if recipes:
    name = st.selectbox("Recipe", list(recipes))
    r = recipes[name]
    # Short description: cooking time and ingredients. The steps open only when clicked.
    time = f"**Cooking time:** {r['time']}  \n" if r.get("time") else ""
    st.markdown(f"{time}**Ingredients:** {', '.join(r['ingredients'])}")
    if r.get("steps"):
        with st.expander("Cooking instructions"):
            for n, step in enumerate(r["steps"], 1):
                st.markdown(f"{n}. {step}")

    day = st.session_state.day
    st.markdown(f"#### Where to buy it {day.strftime('%A')}")
    open_now = logic.open_markets(common.markets(), day, common.near_point())
    for ing in r["ingredients"]:
        m, confirmed = logic.where_to_buy(ing, open_now)
        left, right = st.columns([2, 3])
        left.write(ing.capitalize())
        if m is None:
            right.write("Not sold at markets" if logic.category_for(ing) is None
                        else "Not sold at farmers markets that day")
        else:
            right.write(f"{m['name']} · {m['miles']} mi" + ("" if confirmed else " (ask; products not confirmed)"))

    if st.button("Delete this recipe"):
        del recipes[name]
        common.save_recipes()
        st.rerun()
    st.caption("Matched by type of product. Markets don't publish what is in stock, so items aren't guaranteed.")
else:
    st.info("No recipes yet. Add your own below, or tap + Save on a meal in the Season tab.")

st.markdown("#### Add a recipe")
with st.form("add", clear_on_submit=True):
    new_name = st.text_input("Recipe name", placeholder="Veggie frittata")
    new_time = st.text_input("Time", placeholder="35 min")
    new_ings = st.text_input("Ingredients, separated by commas", placeholder="eggs, spinach, potatoes, cheese")
    new_steps = st.text_area("Steps, one per line", placeholder="Cook the potatoes.\nAdd the eggs and bake.")
    if st.form_submit_button("+ Add recipe", type="primary") and new_name and new_ings:
        recipes[new_name] = {"time": new_time,
                             "ingredients": [i.strip() for i in new_ings.split(",") if i.strip()],
                             "steps": [s.strip() for s in new_steps.splitlines() if s.strip()]}
        common.save_recipes()
        st.rerun()
