"""Weekly update: post this weekend's open farmers markets to Telegram and write an RSS feed.

GitHub Actions runs this every Friday (see .github/workflows/weekly.yml).
  - Telegram: needs the secrets TELEGRAM_TOKEN (from @BotFather) and TELEGRAM_CHAT
    (the channel, like @freshmarkets_chicago). The bot must be an admin of the channel.
  - RSS: writes feed.xml (this week's markets), which people can follow in any RSS reader.

Run it yourself:  python3 weekly.py
"""
import os
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from html import escape
from pathlib import Path

import requests

import logic

SITE = "https://freshmarkets.streamlit.app"
SOUTH_LOOP = (41.8731, -87.6270)          # distances are from the South Loop


def upcoming_days(today=None):
    """The coming Friday, Saturday and Sunday."""
    today = today or date.today()
    friday = today + timedelta((4 - today.weekday()) % 7)
    return [friday + timedelta(i) for i in range(3)]


def open_by_day(markets, days):
    """{day: list of (name, hours, address, link)} for each day."""
    out = {}
    for d in days:
        found = logic.open_markets(markets, d, SOUTH_LOOP)
        out[d] = [(m["name"], m["hours"], m["address"], m["link"] == "Y") for _, m in found.iterrows()]
    return out


def telegram_text(schedule):
    lines = ["🥕 <b>FreshMarkets: farmers markets open this weekend</b>"]
    for d, rows in schedule.items():
        lines.append(f"\n<b>{d.strftime('%A, %b %-d')}</b>")
        if not rows:
            lines.append("No markets open.")
        for name, hours, address, link in rows:
            lines.append(f"• {escape(name)}, {hours}, {escape(address)}" + (" (LINK)" if link else ""))
    lines.append(f"\nMore, with a map and seasonal food: {SITE}")
    return "\n".join(lines)


def send_telegram(text):
    token, chat = os.environ.get("TELEGRAM_TOKEN"), os.environ.get("TELEGRAM_CHAT")
    if not token or not chat:
        print("Telegram not set up (no TELEGRAM_TOKEN / TELEGRAM_CHAT). Skipping.")
        return
    r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", timeout=20,
                      data={"chat_id": chat, "text": text, "parse_mode": "HTML",
                            "disable_web_page_preview": "true"})
    print("Telegram:", r.status_code, r.text[:200])
    r.raise_for_status()


def write_rss(schedule, path=Path(__file__).parent / "feed.xml"):
    now = format_datetime(datetime.now(timezone.utc))
    items = []
    for d, rows in schedule.items():
        desc = "; ".join(f"{n} ({h}, {a})" for n, h, a, _ in rows) or "No markets open."
        items.append(f"""  <item>
    <title>{escape(d.strftime('%A, %b %-d'))}: {len(rows)} farmers market(s) open</title>
    <link>{SITE}</link>
    <guid isPermaLink="false">freshmarkets-{d.isoformat()}</guid>
    <pubDate>{now}</pubDate>
    <description>{escape(desc)}</description>
  </item>""")
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>FreshMarkets: Chicago farmers markets this weekend</title>
  <link>{SITE}</link>
  <description>Farmers markets open in Chicago this Friday to Sunday. Updated every Friday.</description>
  <lastBuildDate>{now}</lastBuildDate>
{chr(10).join(items)}
</channel>
</rss>
"""
    path.write_text(xml)
    print("Wrote", path)


if __name__ == "__main__":
    schedule = open_by_day(logic.load_markets(), upcoming_days())
    write_rss(schedule)
    send_telegram(telegram_text(schedule))
