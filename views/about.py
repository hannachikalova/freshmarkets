"""About, privacy policy and the feedback form (for real users)."""
from datetime import datetime

import streamlit as st

import common
import logic

common.top_bar("About & feedback", "Tell us what you think")

st.markdown("""
**FreshMarkets** helps Chicagoans find where to buy food directly from farmers: which farmers
markets are open on the day you want to shop, how far they are, what they sell and whether they
accept LINK. It's a student project for COMP 150 at Loyola University Chicago
(Hanna Chikalova and Kamali Cooper).
""")

st.markdown("#### Get weekly updates")
rss = "https://raw.githubusercontent.com/hannachikalova/freshmarkets/main/feed.xml"
try:
    channel = st.secrets["TELEGRAM_CHANNEL"].lstrip("@")
except Exception:
    channel = None
lines = []
if channel:
    lines.append(f"- **Telegram:** join [t.me/{channel}](https://t.me/{channel}). Every Friday we post "
                 "the farmers markets open that weekend.")
lines.append(f"- **RSS feed:** follow [{rss}]({rss}) in any RSS reader (like Feedly). It updates every Friday.")
st.markdown("\n".join(lines))

st.markdown("#### Leave feedback")
with st.form("feedback", clear_on_submit=True):
    name = st.text_input("First name (optional)")
    rating = st.slider("How useful is FreshMarkets?", 1, 5, 4,
                       help="1 = not useful, 5 = very useful")
    used = st.multiselect("What did you try?", ["Markets list", "Map", "My location",
                                                "Seasonal food", "Meals and cooking steps",
                                                "My recipes"])
    liked = st.text_area("What did you like?")
    improve = st.text_area("What should we improve?")
    agree = st.checkbox("I agree that my feedback (and first name, if I gave one) can be shown "
                        "in our class presentation.")
    sent = st.form_submit_button("Send feedback", type="primary")
if sent:
    if not (liked.strip() or improve.strip()):
        st.error("Please write at least one comment.")
    elif not agree:
        st.error("Please check the box so we can use your feedback.")
    else:
        row = {"created_at": datetime.now().isoformat(timespec="seconds"), "name": name.strip(),
               "rating": rating, "used_for": ", ".join(used), "liked": liked.strip(),
               "improve": improve.strip()}
        try:
            logic.save_feedback(row, common.database())
            st.success("Thank you! Your feedback was sent.")
        except Exception:
            st.error("Sorry, we couldn't save your feedback right now. Please try again later.")

st.markdown("#### Privacy policy")
st.markdown("""
- **What we collect:** only what you type in the feedback form (an optional first name, your
  rating and comments) and the recipes you save. We don't ask for your email, phone or last name.
- **Your location:** if you tap *Use my location*, your browser asks for permission. Your location
  is used only on your screen to sort markets by distance. It is **not saved or sent to us**.
- **Where it's stored:** feedback and saved recipes are stored in our Supabase database. Only our
  team can see feedback. We use it only for this class project and delete it after the course.
- **No ads, no tracking, no selling data.**
- **Questions or delete your feedback:** write to us through our GitHub page:
  [github.com/hannachikalova/freshmarkets](https://github.com/hannachikalova/freshmarkets).

*Last updated: November 30, 2026.*
""")
st.caption("Data: City of Chicago 2026 farmers market schedule, market websites, Chicago Sun-Times 2026 guide, "
           "University of Illinois Extension, USDA FoodData Central.")
