"""Turn our market list into data/markets.csv for the website.

What it does:
  1. Reads data/markets_2026_raw.csv (our checked market list).
  2. For every market without latitude/longitude, asks the free US Census
     Geocoder for the coordinates of its address.
  3. Renames the columns to what the website expects and saves data/markets.csv.

Run it from the freshmarkets folder (needs internet):
    python3 geocode.py

Run it again any time the market list changes. Markets that still have no
coordinates are printed at the end so you can fix the address or look the
coordinates up in Google Maps (right-click the spot) and type them in.
"""
import re
import time

import pandas as pd
import requests

from logic import DATA

URL = "https://geocoding.geo.census.gov/geocoder/locations/onelineaddress"


def clean_address(address):
    """'1257-1320 W. Sunnyside Ave.' -> '1257 W. Sunnyside Ave., Chicago, IL'"""
    address = re.sub(r"^(\d+)\s*-\s*\d+", r"\1", str(address).strip())
    return f"{address}, Chicago, IL"


def geocode(address):
    """Return (latitude, longitude) for an address, or (None, None) if not found."""
    params = {"address": clean_address(address), "benchmark": "Public_AR_Current", "format": "json"}
    try:
        matches = requests.get(URL, params=params, timeout=20).json()["result"]["addressMatches"]
    except Exception as err:                      # no internet, timeout, bad answer...
        print("   error:", err)
        return None, None
    if not matches:
        return None, None
    c = matches[0]["coordinates"]
    return c["y"], c["x"]                         # y = latitude, x = longitude


def main():
    raw = pd.read_csv(DATA / "markets_2026_raw.csv")
    df = raw.rename(columns={"link_accepted": "link", "product_categories": "products"})

    missing = []
    for i, row in df.iterrows():
        if pd.notna(row["latitude"]) and pd.notna(row["longitude"]):
            continue                              # already has coordinates
        if pd.isna(row["address"]):
            missing.append(row["name"] + " (no address)")
            continue
        lat, lon = geocode(row["address"])
        print(f"{row['name']}: {lat}, {lon}")
        if lat is None:
            missing.append(f"{row['name']} ({row['address']})")
        df.loc[i, ["latitude", "longitude"]] = [lat, lon]
        time.sleep(0.3)                           # be polite to the free service

    df.to_csv(DATA / "markets.csv", index=False)
    print(f"\nSaved data/markets.csv with {len(df)} markets.")
    if missing:
        print("These still need coordinates (fix the address, or add them by hand):")
        for m in missing:
            print("  -", m)


if __name__ == "__main__":
    main()
