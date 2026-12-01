"""Analysis: charts that answer our questions (made by analysis.py)."""
import json

import streamlit as st

import common
import logic

common.top_bar("Analysis", "What the data tells us")
st.markdown("Our question: **where can Chicagoans buy directly from farmers, on which day, in which "
            "season, how far away, and what can they buy?** Each chart answers one part.")

charts = logic.DATA.parent / "charts"
for i, c in enumerate(json.loads((charts / "takeaways.json").read_text()), 1):
    st.markdown(f"#### {i}. {c['question']}")
    st.image(str(charts / c["file"]), use_container_width=True)
    st.info(c["takeaway"])

st.caption("Data: City of Chicago 2026 farmers market schedule, market websites and the Chicago Sun-Times "
           "2026 guide (checked by our team); University of Illinois Extension; US Census Geocoder. "
           "Distances are straight-line miles. Charts made with pandas and matplotlib in analysis.py.")
