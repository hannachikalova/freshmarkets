"""Build data/products.csv and data/meals.csv.

Sources
  Months:    University of Illinois Extension, "What's in Season" chart
             https://extension.illinois.edu/sites/default/files/cjmmwhatsinseason.pdf
             (the chart covers April-November). Crops tagged "Winter" on the
             Illinois Grown pages (stored crops) also get Dec-Feb.
  More info: Illinois Extension "Illinois Grown" pages (how to choose and store)
             https://eat-move-save.extension.illinois.edu/eat/illinois-grown
  Nutrition: USDA FoodData Central, SR Legacy, raw food, per 100 g
             https://fdc.nal.usda.gov
  % Daily Value uses the FDA daily values: vitamin C 90 mg, vitamin A 900 mcg RAE,
  vitamin K 120 mcg, folate 400 mcg DFE, potassium 4700 mg.
  Meals: written by us (meals_data.py).

Run:  python3 build_products.py
"""
import pandas as pd

from logic import DATA
from meals_data import MEALS

IG = "https://eat-move-save.extension.illinois.edu/eat/illinois-grown/"
WINTER = [12, 1, 2]
DV = {"Vitamin C": 90, "Vitamin A": 900, "Vitamin K": 120, "Folate": 400, "Potassium": 4700}

# name: picture, category, months, Illinois Grown page,
#       kcal, protein g, fiber g, sugar g, vit C mg, vit A mcg, vit K mcg, folate mcg, potassium mg,
#       description, why it's healthy, [meal names]
FOODS = {
 "Apples": ("apple", "fruit", [6, 7, 8, 9, 10, 11], "apples", 52, 0.3, 2.4, 10.4, 4.6, 3, 2.2, 3, 107,
   "Crisp Illinois apples, from early summer kinds to fall favorites. Keep them in the fridge to stay crunchy.",
   "A medium apple has about 4 g of fiber, much of it pectin in the skin, which helps digestion and keeps you full. Apples also have antioxidants called polyphenols and are naturally sweet, so they make a good swap for candy.",
   ["Apple cinnamon oatmeal", "Apple and cheese plate"]),
 "Artichokes": ("artichoke", "vegetables", [7, 8], "", 47, 3.3, 5.4, 1.0, 11.7, 1, 14.8, 68, 370,
   "A short summer treat. Steam the whole head and dip the leaves in butter or lemon.",
   "Artichokes are one of the highest-fiber vegetables: one medium artichoke has about 7 g. They are also a good source of folate and contain inulin, a fiber that feeds healthy gut bacteria.",
   ["Steamed artichoke with lemon butter"]),
 "Asparagus": ("asparagus", "vegetables", [4, 5, 6], "asparagus", 20, 2.2, 2.1, 1.9, 5.6, 38, 41.6, 52, 202,
   "Crisp green spears with a short spring season. Roast or grill with olive oil.",
   "Asparagus is very low in calories and a good source of vitamin K and folate. Folate helps your body make new cells, and it also contains inulin, a fiber that supports gut health.",
   ["Roasted asparagus", "Asparagus omelet"]),
 "Green beans": ("beans", "vegetables", [6, 7, 8], "", 31, 1.8, 2.7, 3.3, 12.2, 35, 43.0, 33, 211,
   "Snap beans that should break with a clean snap. Cook quickly to keep them bright green.",
   "Green beans are low in calories and give you fiber, vitamin C and vitamin K, which helps keep bones strong. They are an easy vegetable to add to almost any meal.",
   ["Garlic green beans", "Green bean and potato salad"]),
 "Bell peppers": ("pepper", "vegetables", [7, 8, 9, 10, 11], "", 20, 0.9, 1.7, 2.4, 80.4, 18, 7.4, 10, 175,
   "Sweet, crunchy peppers. Green ones are picked early; red, yellow and orange ones ripen longer and taste sweeter.",
   "Bell peppers are one of the best sources of vitamin C: half a pepper covers most of a day's needs, and red peppers have even more. Vitamin C helps your immune system and helps your body absorb iron.",
   ["Stuffed peppers", "Pepper and egg scramble"]),
 "Blueberries": ("blueberries", "fruit", [6, 7, 8, 9], "berries", 57, 0.7, 2.4, 10.0, 9.7, 3, 19.3, 6, 77,
   "Summer berries (blueberries, raspberries, blackberries). Don't wash them until you eat them.",
   "Blueberries get their color from anthocyanins, antioxidants that studies link to heart and brain health. They also give you fiber and vitamin K for few calories.",
   ["Berry yogurt bowl", "Blueberry pancakes"]),
 "Broccoli": ("broccoli", "vegetables", [6, 7, 8, 9, 10], "broccoli", 34, 2.8, 2.6, 1.7, 89.2, 31, 101.6, 63, 316,
   "Pick tight, dark green heads. Roasting makes it sweet and crispy.",
   "Just 100 g of broccoli gives you about a full day of vitamin C and most of your vitamin K. It also has fiber, folate and more protein than most vegetables.",
   ["Roasted broccoli", "Broccoli cheddar soup"]),
 "Cabbage": ("cabbage", "vegetables", [5, 6, 7, 9, 10, 11], "cabbage", 25, 1.3, 2.5, 3.2, 36.6, 5, 76.0, 43, 170,
   "Heavy, tight heads keep for weeks in the fridge. Great raw in slaw or cooked in soups.",
   "Cabbage is cheap, filling and high in vitamins C and K. It keeps for weeks, so it's an easy way to eat vegetables even when you can't shop often.",
   ["Crunchy coleslaw", "Cabbage and sausage skillet"]),
 "Carrots": ("carrot", "vegetables", [6, 7, 8, 9], "", 41, 0.9, 2.8, 4.7, 5.9, 835, 13.2, 19, 320,
   "Sweet, crunchy roots. Cut off the green tops when you get home so the carrots stay crisp.",
   "Carrots are full of beta-carotene, which your body turns into vitamin A: 100 g covers almost a whole day. Vitamin A is important for your eyes (especially seeing in dim light), skin and immune system.",
   ["Roasted carrots with honey", "Carrot soup"]),
 "Cauliflower": ("cauliflower", "vegetables", [8, 9, 10], "", 25, 1.9, 2.0, 1.9, 48.2, 0, 15.5, 57, 299,
   "Look for creamy white, firm heads. Roast it or mash it like potatoes.",
   "Cauliflower has about half a day's vitamin C in 100 g and very few calories. You can use it instead of rice or potatoes to make a meal lighter.",
   ["Roasted cauliflower", "Cauliflower mash"]),
 "Cherries": ("cherries", "fruit", [5, 6, 7], "cherries", 63, 1.1, 2.1, 12.8, 7.0, 3, 2.1, 4, 222,
   "Sweet and tart cherries have a short early-summer season. Pick shiny, firm ones with green stems.",
   "Cherries contain antioxidants and potassium. Tart cherries have been studied for easing sore muscles after exercise and for sleep, because they contain a little melatonin.",
   ["Cherry yogurt parfait"]),
 "Sweet corn": ("corn", "vegetables", [7, 8, 9, 10], "corn", 86, 3.3, 2.0, 6.3, 6.8, 9, 0.3, 42, 270,
   "An Illinois summer classic. Cook it the day you buy it, when it's sweetest.",
   "Sweet corn is a whole grain, with fiber, folate and potassium. Yellow corn also has lutein and zeaxanthin, antioxidants that protect your eyes.",
   ["Grilled corn on the cob", "Corn and tomato salad"]),
 "Cucumbers": ("cucumber", "vegetables", [8, 9, 10], "", 15, 0.7, 0.5, 1.7, 2.8, 5, 16.4, 7, 147,
   "Cool and crunchy. Choose firm ones without soft spots.",
   "Cucumbers are about 95% water, so they help keep you hydrated on hot days. They have very few calories and some vitamin K; keep the peel on for the most nutrients.",
   ["Cucumber yogurt salad", "Cucumber tomato salad"]),
 "Eggplant": ("eggplant", "vegetables", [6, 7, 8, 9], "", 25, 1.0, 3.0, 3.5, 2.2, 1, 3.5, 22, 229,
   "Choose shiny, heavy eggplants. Roast or grill until soft.",
   "Eggplant is low in calories and high in fiber. Its purple skin has nasunin, an antioxidant, so leave the skin on when you cook it.",
   ["Roasted eggplant", "Eggplant parmesan"]),
 "Garlic": ("garlic", "vegetables", [6, 7, 8, 9, 10, 11] + WINTER, "garlic", 149, 6.4, 2.1, 1.0, 31.2, 0, 1.7, 3, 401,
   "Fresh local garlic is milder and juicier. Store bulbs in a cool, dry place, not the fridge.",
   "You eat garlic in small amounts, but it adds big flavor, so you can use less salt. It contains allicin, a compound studied for heart health; let chopped garlic sit 10 minutes before cooking to get more of it.",
   ["Garlic butter toast", "Garlic roasted potatoes"]),
 "Grapes": ("grapes", "fruit", [7, 8, 9, 10], "grapes", 69, 0.7, 0.9, 15.5, 3.2, 3, 14.6, 2, 191,
   "Late-summer grapes. Look for plump grapes firmly attached to the stem.",
   "Grapes are a naturally sweet snack with vitamin K and antioxidants, including resveratrol in red and purple grapes. They are also mostly water, so they help with hydration.",
   ["Frozen grape snack", "Chicken salad with grapes"]),
 "Greens (kale)": ("kale", "vegetables", [5, 10, 11] + WINTER, "greens", 35, 2.9, 4.1, 1.0, 93.4, 241, 389.6, 62, 348,
   "Kale, collards and other cooking greens. They get sweeter after a frost.",
   "Kale is one of the most nutrient-dense foods: 100 g has about 3 days of vitamin K, a full day of vitamin C and a lot of vitamin A. It also has calcium and fiber.",
   ["Garlic sauteed kale", "Kale and egg breakfast"]),
 "Herbs (basil)": ("basil", "vegetables", [8, 9, 10], "", 23, 3.2, 1.6, 0.3, 18.0, 264, 414.8, 68, 295,
   "Fresh basil, parsley, dill and more. Keep basil on the counter in a glass of water.",
   "Fresh herbs add lots of flavor with almost no calories or salt. Basil and parsley are very rich in vitamin K, even in the small amounts you use in cooking.",
   ["Fresh tomato basil pasta", "Herb omelet"]),
 "Horseradish": ("horseradish", "vegetables", [6, 7, 8, 9, 10, 11], "", 48, 1.2, 3.3, 8.0, 24.9, 0, 1.3, 57, 246,
   "A spicy root. Southwestern Illinois grows much of the world's horseradish. Grate it fresh. (Nutrition is for prepared horseradish.)",
   "Horseradish is used in small amounts, so it adds a strong flavor without fat. It contains glucosinolates, the same compounds found in broccoli and cabbage, plus some vitamin C.",
   ["Horseradish beef sandwich"]),
 "Leeks": ("leek", "vegetables", [5, 6, 7, 8], "", 61, 1.5, 1.8, 3.9, 12.0, 83, 47.0, 64, 180,
   "A mild, sweet cousin of the onion. Wash well: dirt hides between the layers.",
   "Leeks are a good source of vitamin K, vitamin A and folate. Like onions and garlic, they have prebiotic fiber that feeds healthy gut bacteria.",
   ["Potato leek soup"]),
 "Lettuce": ("lettuce", "vegetables", [4, 5, 6, 8, 9, 10], "lettuce", 15, 1.4, 1.3, 0.8, 9.2, 370, 126.3, 38, 194,
   "Tender leaves for salads and sandwiches. Wrap in a paper towel in the fridge.",
   "Leaf lettuce has more vitamins than you might think: 100 g gives you over a day of vitamin K and about 40% of your vitamin A. Darker leaves have more nutrients than pale iceberg.",
   ["Simple garden salad", "Lettuce wraps"]),
 "Melons": ("melon", "fruit", [6, 7, 8, 9], "melons", 34, 0.8, 0.9, 7.9, 36.7, 169, 2.5, 21, 267,
   "Cantaloupe and watermelon. A ripe melon feels heavy and smells sweet at the stem end.",
   "Melons are about 90% water, so they're great for staying hydrated in summer. Cantaloupe is high in vitamins A and C. (Nutrition is for cantaloupe.)",
   ["Melon fruit salad"]),
 "Nectarines": ("nectarine", "fruit", [6, 7, 8, 9], "", 44, 1.1, 1.7, 7.9, 5.4, 17, 2.2, 5, 201,
   "Smooth-skinned cousins of peaches. Ripe ones give a little when pressed.",
   "Nectarines are a sweet, low-calorie snack with fiber, potassium and some vitamins A and C. Eat the skin, which has most of the fiber.",
   ["Nectarine yogurt bowl"]),
 "Okra": ("okra", "vegetables", [6, 7, 8, 9, 10], "", 33, 1.9, 3.2, 1.5, 23.0, 36, 31.3, 60, 299,
   "Pick small, bright pods (under 4 inches). Roast or add to stews.",
   "Okra is a good source of fiber, vitamin C, vitamin K and folate. Its soluble fiber (the part that makes it slimy) can help lower cholesterol.",
   ["Roasted okra", "Okra and tomato stew"]),
 "Onions": ("onion", "vegetables", [4, 5, 6, 7, 8, 9, 10, 11] + WINTER, "onions", 40, 1.1, 1.7, 4.2, 7.4, 0, 0.4, 19, 146,
   "The base of so many meals. Store dry onions in a cool, dark place, away from potatoes.",
   "Onions are low in calories and contain quercetin, an antioxidant, plus prebiotic fiber for your gut. Cooking with onions adds flavor so you need less salt.",
   ["Caramelized onion toast", "Carrot soup"]),
 "Peaches": ("peach", "fruit", [6, 7, 8, 9], "peaches", 39, 0.9, 1.5, 8.4, 6.6, 16, 2.6, 4, 190,
   "Juicy summer peaches. Let them ripen on the counter, then eat soon.",
   "Peaches are low in calories and give you vitamin C, potassium and fiber. Their natural sweetness makes them a healthy dessert.",
   ["Grilled peaches with honey", "Peach smoothie"]),
 "Peas": ("peas", "vegetables", [4, 5, 6, 7, 8, 9, 10, 11], "peas", 81, 5.4, 5.1, 5.7, 40.0, 38, 24.8, 65, 244,
   "Sweet and tender. Eat them raw from the pod or add to pasta.",
   "Peas are one of the most protein-rich vegetables (over 5 g per 100 g) and have lots of fiber, so they keep you full. They also give you almost half a day of vitamin C and have no fat or salt.",
   ["Pasta with peas", "Pea and mint salad"]),
 "Plums": ("plum", "fruit", [6, 7, 8, 9, 10], "plums", 46, 0.7, 1.4, 9.9, 9.5, 17, 6.4, 5, 157,
   "Sweet-tart summer plums. Ripe ones are slightly soft at the tip.",
   "Plums contain fiber, vitamin C and antioxidants. Dried plums (prunes) are well known for helping digestion.",
   ["Plum oatmeal"]),
 "Potatoes": ("potato", "vegetables", [6, 7, 8, 9, 10, 11] + WINTER, "potatoes", 77, 2.1, 2.1, 0.8, 19.7, 0, 2.0, 15, 425,
   "Store in a cool, dark place (not the fridge). Remove any green spots before cooking.",
   "A potato has more potassium than a banana, which helps control blood pressure, plus vitamin C and fiber, especially in the skin. Baked or roasted is healthier than fried.",
   ["Roasted potatoes", "Potato and egg hash"]),
 "Sweet potatoes": ("sweet_potato", "vegetables", [8, 9, 10, 11] + WINTER, "sweet-potatoes", 86, 1.6, 3.0, 4.2, 2.4, 709, 1.8, 11, 337,
   "Orange, naturally sweet roots that store well into winter.",
   "Sweet potatoes are extremely high in beta-carotene: 100 g covers almost 80% of your daily vitamin A, good for your eyes and immune system. They also have fiber and potassium.",
   ["Baked sweet potato", "Sweet potato and black bean bowl"]),
 "Pumpkins": ("pumpkin", "vegetables", [8, 9, 10, 11], "pumpkins", 26, 1.0, 0.5, 2.8, 9.0, 426, 1.1, 16, 340,
   "Illinois grows most of the country's pumpkins. Small \"pie\" pumpkins are best for cooking.",
   "Pumpkin is rich in vitamin A and potassium and has very few calories. Its seeds are a good source of protein, magnesium and zinc.",
   ["Pumpkin soup", "Roasted pumpkin seeds"]),
 "Radishes": ("radish", "vegetables", [5, 6, 7, 8, 9, 10], "radishes", 16, 0.7, 1.6, 1.9, 14.8, 0, 1.3, 25, 233,
   "Crunchy and peppery. Remove the greens when you get home so the roots stay firm.",
   "Radishes are almost calorie-free and give you vitamin C and fiber. Their peppery taste comes from the same healthy compounds found in cabbage and broccoli.",
   ["Radish toast", "Simple garden salad"]),
 "Rhubarb": ("rhubarb", "vegetables", [5, 6, 7, 8, 9, 10], "rhubarb", 21, 0.9, 1.8, 1.1, 8.0, 5, 29.3, 7, 288,
   "Tart red stalks, usually cooked with fruit and sugar. Eat only the stalks; the leaves are toxic.",
   "Rhubarb stalks are low in calories and a good source of vitamin K and fiber. Because it's so tart, it's usually cooked with sugar, so enjoy it as a treat.",
   ["Strawberry rhubarb crisp"]),
 "Spinach": ("spinach", "vegetables", [4, 5, 6, 9, 10, 11], "", 23, 2.9, 2.2, 0.4, 28.1, 469, 482.9, 194, 558,
   "Tender green leaves for salads or quick cooking. A big pile cooks down to a little.",
   "Spinach is packed with nutrients: 100 g has about 4 days of vitamin K, half a day of vitamin A and folate, plus iron and magnesium. Eat it with a vitamin C food (like strawberries) to absorb more iron.",
   ["Spinach and egg scramble", "Strawberry spinach salad"]),
 "Zucchini (summer squash)": ("zucchini", "vegetables", [5, 6, 7, 8], "", 17, 1.2, 1.0, 2.5, 17.9, 10, 4.3, 24, 261,
   "Mild summer squash. Smaller ones are more tender and less watery.",
   "Zucchini is very low in calories (17 per 100 g) and has vitamin C and potassium. It's mostly water, so it adds volume to meals without many calories.",
   ["Zucchini and egg skillet", "Grilled zucchini"]),
 "Butternut squash (winter squash)": ("butternut", "vegetables", [9, 10, 11] + WINTER, "winter-squash", 45, 1.0, 2.0, 2.2, 21.0, 532, 1.1, 27, 352,
   "Hard-skinned squash that keeps for months, so you can still buy it at winter markets.",
   "Butternut squash is loaded with beta-carotene (vitamin A) and is a good source of vitamin C, potassium and fiber. It's a filling, naturally sweet food for winter.",
   ["Roasted butternut squash", "Butternut squash soup"]),
 "Strawberries": ("strawberry", "fruit", [5, 6], "", 32, 0.7, 2.0, 4.9, 58.8, 1, 2.2, 24, 153,
   "Sweet, juicy summer berries grown by Illinois farms. Best eaten within 2–3 days of buying.",
   "One cup gives you more vitamin C than an orange. Strawberries are high in fiber and antioxidants and low in calories, and their natural sweetness can replace sugary snacks.",
   ["Strawberry spinach salad", "Yogurt & strawberry bowl", "Strawberry smoothie"]),
 "Tomatoes": ("tomato", "vegetables", [6, 7, 8, 9, 10], "tomatoes", 18, 0.9, 1.2, 2.6, 13.7, 42, 7.9, 15, 237,
   "Store ripe tomatoes on the counter, not the fridge, so they keep their flavor.",
   "Tomatoes contain lycopene, an antioxidant linked to heart health; cooking tomatoes with a little oil helps your body absorb more of it. They also have vitamin C and potassium.",
   ["Tomato toast", "Fresh tomato salad"]),
 "Turnips": ("turnip", "vegetables", [6, 7, 8, 9, 10], "turnips", 28, 0.9, 1.8, 3.8, 21.0, 0, 0.1, 15, 191,
   "Small turnips are sweet and tender; the greens are edible too.",
   "Turnips are low in calories with vitamin C and fiber. Their leafy tops are even more nutritious, with lots of vitamins K and A.",
   ["Roasted turnips and carrots"]),
 "Eggs": ("egg", "eggs", list(range(1, 13)), "", 143, 12.6, 0.0, 0.4, 0.0, 160, 0.3, 47, 138,
   "Fresh eggs from local farms, sold at markets all year.",
   "Eggs are an inexpensive source of complete protein (about 6 g per egg). The yolk has vitamin B12, vitamin D and choline, which is important for the brain.",
   ["Spinach and egg scramble", "Asparagus omelet", "Herb omelet"]),
}


def vitamins(c, a, k, folate, potassium):
    """Top vitamins/minerals as '% of daily value', biggest first."""
    pct = {"Vitamin C": c, "Vitamin A": a, "Vitamin K": k, "Folate": folate, "Potassium": potassium}
    pct = {n: round(v / DV[n] * 100) for n, v in pct.items()}
    top = sorted(((n, p) for n, p in pct.items() if p >= 2), key=lambda x: -x[1])[:4]
    return ";".join(f"{n}:{p}" for n, p in top) or "Potassium:1"


def main():
    rows = []
    for name, f in FOODS.items():
        pic, cat, months, page, kcal, prot, fib, sug, c, a, k, fol, pot, desc, why, meals = f
        for m in meals:
            assert m in MEALS, f"{name}: meal '{m}' is missing from meals_data.py"
        rows.append({"name": name, "pic": pic, "category": cat,
                     "months": ";".join(str(m) for m in months), "description": desc,
                     "kcal": kcal, "protein_g": prot, "fiber_g": fib, "sugar_g": sug,
                     "vitamins": ("Selenium:56;Vitamin B12:37;Vitamin A:18;Folate:12" if name == "Eggs"
                                  else vitamins(c, a, k, fol, pot)), "why_healthy": why,
                     "meals": ";".join(meals),
                     "info_url": IG + page if page else ""})
    pd.DataFrame(rows).sort_values("name").to_csv(DATA / "products.csv", index=False)

    meal_rows = [{"name": n, "time": t, "ingredients": ";".join(ings), "steps": "|".join(steps)}
                 for n, (t, ings, steps) in MEALS.items()]
    pd.DataFrame(meal_rows).to_csv(DATA / "meals.csv", index=False)
    print(f"Saved {len(rows)} products and {len(meal_rows)} meals")


if __name__ == "__main__":
    main()
