# FreshMarkets

Find where to buy food directly from farmers in Chicago: which farmers markets are open on the day you want to shop, how far away they are, what they sell and whether they accept LINK (SNAP). Plus a seasonal food guide with nutrition and meal ideas, and saved recipes.

COMP 150-003 Final Project · Hanna Chikalova, Kamali Cooper

**Live site:** https://freshmarkets.streamlit.app

**Who it's for:** Chicago residents who want fresh, farm-grown food but don't know where or when farmers markets are open, especially people without a car.

## Screenshots

| Markets open on a day, nearest first | Seasonal food in Illinois |
|---|---|
| ![Markets](screenshots/markets.png) | ![Seasonal food](screenshots/seasonal_food.png) |
| **Product page: nutrition and vitamins** | **Meals with cooking instructions** |
| ![Product page](screenshots/product_page.png) | ![Meals](screenshots/meals.png) |

---

## 1. Run it on your laptop (first time)

1. **Install Python** from https://www.python.org/downloads (check "Add Python to PATH" on Windows).
2. **Unzip** this folder somewhere easy, like your Desktop.
3. **Open a terminal in the folder.**
   - Mac: open Terminal, type `cd ` (with a space), drag the `freshmarkets` folder into the window, press Enter.
   - Windows: open the folder, click the address bar, type `cmd`, press Enter.
4. **Install the libraries** (only once):
   ```
   pip install -r requirements.txt
   ```
   (On a Mac, if `pip` isn't found, use `pip3`.)
5. **Start the app:**
   ```
   streamlit run app.py
   ```
   Your browser opens the app at http://localhost:8501. To stop it, press `Ctrl + C` in the terminal.

Before the first run, add the coordinates: `python3 geocode.py` (see section 3).

Tip: in winter most outdoor markets are closed. Use **"Or pick another date"** and choose a Saturday in June to see the app full.

## 2. What each file does

| File | What it is |
|---|---|
| `app.py` | Starts the app and creates the 4 tabs |
| `views/markets.py` | Markets list (home) and Market details |
| `views/map.py` | Map of open markets |
| `views/season.py` | Seasonal food and Product page |
| `views/recipes.py` | My recipes |
| `logic.py` | All the calculations: open on which day, distance, season, recipe matching |
| `common.py` | Shared pieces: loading data, the green top bar, food pictures, remembered choices |
| `art.py` | Our hand-drawn food pictures (small SVG cartoons, same as the Check-in 3 mockups) |
| `meals_data.py` | Meal ideas with ingredients and cooking steps (we wrote them) |
| `data/meals.csv` | The meals, made by `build_products.py` |
| `supabase_setup.sql` | Makes the recipes table in Supabase |
| `data/my_recipes.json` | My recipes (the user's own; starts with our example, a farmers market veggie frittata) |
| `data/markets_2026_raw.csv` | The market list (The City of Chicago 2026 schedule, checked and corrected by hand for every market Nov 30) |
| `geocode.py` | Adds map coordinates and makes `data/markets.csv` |
| `data/markets.csv` | The markets the website reads |
| `data/products.csv` | Seasonal products: nutrition, vitamins, meal ideas |
| `analysis.py` | Makes the 6 Analysis charts in `charts/` (run `python3 analysis.py`) |
| `views/analysis.py` | Analysis page: the charts with a takeaway each |
| `views/about.py` | About, feedback form and privacy policy |
| `weekly.py` | Every Friday: posts this weekend's markets to Telegram and writes `feed.xml` (RSS) |
| `.github/workflows/weekly.yml` | Runs `weekly.py` every Friday on GitHub Actions |
| `feed.xml` | The RSS feed |
| `build_products.py` | Makes `data/products.csv` (season months, nutrition, meals) |
| `data/neighborhoods.csv` | Neighborhood → coordinates, for distance |
| `.streamlit/config.toml` | Colors (beige + brown) |

## 3. The market data (important)

- **`data/markets_2026_raw.csv`** is our 2026 market list from the City of Chicago farmers market schedule. This is the **updated version** (52 rows): fixed, with websites, products and LINK added.
- We added **5 indoor winter markets**: Green City Market at Avondale (Saturdays, Dec 5 – Mar 20), Logan Square Indoor (Saturdays, Nov 28 – Mar 27), Wicker Park Indoor (select Sundays, Dec 6 – Mar 14), the Winter Indoor Market at Water Tower Place (Sundays, Jan 3 – Mar 21, 2027) and the 61st Street indoor market at Experimental Station (selected Saturdays, Nov – Apr).
- **Farm stores (`type` = store):** Farm on Ogden (Tue–Sat, year-round; produce grown by Chicago Botanic Garden's Windy City Harvest farmers). A store has one row per day it's open, so the same "open on this day" code works for it. Also added the Logan Square (Saturdays) and Wicker Park (Sundays) indoor winter markets.
- **We checked every market (Nov 30, 2026)** against market websites, the Sun-Times 2026 guide and CBS Chicago's copy of the city list. We added a `website` column, filled `product_categories` where a source says what vendors sell, fixed LINK where it was confirmed, and corrected wrong dates and addresses (Ravenswood, Mercado de Colores, Northcenter, Plant Chicago, Printers Row, Farm on Ogden, Uptown, Andersonville, 61st Street). Empty cells mean we couldn't confirm it. Full notes: `Chicago farmers markets data check.md`.
- **Run `python3 geocode.py` once** (with internet). It adds latitude/longitude for every address using the free US Census Geocoder and saves **`data/markets.csv`**, which the website reads. Until you run it, the website shows 0 markets.
- At the end it lists any market it couldn't find. Look those up in Google Maps (right-click the spot to copy the coordinates) and type them into `data/markets_2026_raw.csv`, then run `geocode.py` again.
- **Products:** the `product_categories` column lists confirmed product types, like `vegetables;eggs;honey` (allowed words: vegetables, fruit, eggs, meat, dairy, honey, bread). To add more, edit the file and run `geocode.py` again. Markets without confirmed products still show, with the usual products marked "likely, not confirmed".
- **`data/products.csv`** has 40 foods: every fruit and vegetable on the Illinois Extension "What's in Season" chart (Apr–Nov), plus eggs. Storage crops tagged "Winter" on the Illinois Grown pages (potatoes, onions, garlic, greens, sweet potatoes, winter squash) also show Dec–Feb. Nutrition is per 100 g, raw, from USDA FoodData Central (SR Legacy); % daily value uses FDA daily values. To change foods, edit `build_products.py` and run `python3 build_products.py`. Spot-check a few numbers on fdc.nal.usda.gov before the presentation.
- **Pictures:** every food has a drawn cartoon from `art.py` (the `pic` column). Markets show the pictures for the product types they sell; if a market's products aren't confirmed, the app shows the usual farmers-market products faded as "likely, not confirmed".
- **Market products:** `product_categories` = confirmed product types; `also_sells` = other things sources mention (flowers, juice, ...).

## 4. Saving recipes online (database, extra credit)

Recipes save to `data/my_recipes.json` until Supabase is set up; then they save online, so they stay on the live site.
1. Make a free project at https://supabase.com.
2. Open **SQL Editor → New query**, paste everything from `supabase_setup.sql`, click **Run**. This makes the `recipes` table.
3. In **Project Settings → API** copy the **Project URL** and the **anon public** key.
4. On your laptop: copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and paste the two values. (Never put this file on GitHub; `.gitignore` keeps it out.)
5. On Streamlit Cloud: the app's **Settings → Secrets**, paste the same two lines.

The code is in `logic.py` (`load_recipes`, `save_recipes`, using Supabase's REST API with `requests`) and `common.py` (`database()`).

## 5. Put it online (extra credit: GitHub + host it live)

1. Run `python3 geocode.py` first, so `data/markets.csv` has the coordinates.
2. Make a GitHub account and a new **public** repository called `freshmarkets`. Upload all the files in this folder (including the `.streamlit` folder, but not `secrets.toml`).
3. Go to https://share.streamlit.io, sign in with GitHub, click **Create app**, pick the repo, branch `main` and `app.py`, and click **Deploy**.
4. If you use Supabase, paste the secrets under the app's **Settings → Secrets**.
5. You get a public link that works on phones.

## 6. Weekly Telegram post and RSS feed (extra credit)

- **Telegram:** a bot posts the markets open this Friday–Sunday to our channel every Friday.
- **RSS:** `feed.xml`, link: https://raw.githubusercontent.com/hannachikalova/freshmarkets/main/feed.xml
- Both are made by `weekly.py`, run by GitHub Actions (`.github/workflows/weekly.yml`). The bot token is a GitHub secret (`TELEGRAM_TOKEN`, `TELEGRAM_CHAT`), never in the code.

## Data sources

- City of Chicago 2026 farmers market schedule: https://www.chicago.gov/city/en/depts/dca/supp_info/farmers_market_schedule.html
- City of Chicago Data Portal, Farmers Markets 2015 (Check-in 2): https://data.cityofchicago.org/d/x5xx-pszi
- US Census Geocoder: https://geocoding.geo.census.gov/geocoder/
- USDA Local Food Portal: https://www.usdalocalfoodportal.com
- USDA FoodData Central (nutrition): https://fdc.nal.usda.gov
- University of Illinois Extension, Illinois Grown pages: https://eat-move-save.extension.illinois.edu/eat/illinois-grown
- University of Illinois Extension, What's in season: https://extension.illinois.edu/sites/default/files/cjmmwhatsinseason.pdf

## License

MIT License, see `LICENSE`.

## AI usage disclosure

We used Claude (Anthropic) to help write the starter code and this README. We reviewed and can explain every part.
