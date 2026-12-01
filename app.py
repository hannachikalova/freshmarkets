"""FreshMarkets: find where to buy food directly from farmers in Chicago.

Run it with:   streamlit run app.py
"""
import streamlit as st

import common

st.set_page_config(page_title="FreshMarkets", page_icon=":material/storefront:", layout="centered")
common.setup_state()
common.style()

# The four tabs of the app. Each one is its own file in the views/ folder.
pages = st.navigation([
    st.Page("views/markets.py", title="Markets", icon=":material/storefront:", default=True),
    st.Page("views/map.py", title="Map", icon=":material/location_on:"),
    st.Page("views/season.py", title="Season", icon=":material/eco:"),
    st.Page("views/recipes.py", title="Recipes", icon=":material/menu_book:"),
    st.Page("views/analysis.py", title="Analysis", icon=":material/bar_chart:"),
    st.Page("views/about.py", title="About & feedback", icon=":material/chat:"),
])
pages.run()
