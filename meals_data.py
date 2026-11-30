"""Meal ideas for the product pages: time, ingredients and cooking steps.

We wrote these ourselves. Each meal: name -> (time, [ingredients], [steps]).
build_products.py saves them to data/meals.csv.
"""

MEALS = {
 # Strawberries
 "Strawberry spinach salad": ("15 min", ["strawberries", "spinach", "goat cheese", "walnuts", "olive oil", "honey"], [
    "Wash and dry the spinach. Hull the strawberries and slice them.",
    "Toast the walnuts in a dry pan for 3 minutes, stirring, until they smell nutty.",
    "Whisk 2 tbsp olive oil with 1 tsp honey and a pinch of salt.",
    "Toss the spinach and strawberries with the dressing, then top with crumbled goat cheese and walnuts."]),
 "Yogurt & strawberry bowl": ("5 min", ["strawberries", "yogurt", "honey", "oats"], [
    "Slice a handful of strawberries.",
    "Spoon yogurt into a bowl and top with the strawberries and a spoon of oats.",
    "Drizzle with honey and eat right away."]),
 "Strawberry smoothie": ("5 min", ["strawberries", "milk", "banana", "yogurt"], [
    "Hull 1 cup of strawberries and peel the banana.",
    "Blend the fruit with 1 cup milk and 1/2 cup yogurt until smooth.",
    "Taste; add a little honey if it isn't sweet enough."]),
 # Asparagus
 "Roasted asparagus": ("15 min", ["asparagus", "olive oil", "garlic"], [
    "Heat the oven to 425°F. Snap off the woody ends of the asparagus.",
    "Toss with olive oil, minced garlic and a pinch of salt on a baking sheet.",
    "Roast 10–12 minutes, until tender with crispy tips."]),
 "Asparagus omelet": ("10 min", ["asparagus", "eggs", "cheese", "butter"], [
    "Cut 4 asparagus spears into small pieces and cook in butter for 3 minutes.",
    "Beat 2–3 eggs with a pinch of salt and pour over the asparagus.",
    "When the eggs are almost set, add grated cheese, fold in half and serve."]),
 # Peas
 "Pasta with peas": ("20 min", ["peas", "pasta", "parmesan", "butter"], [
    "Boil the pasta in salted water as the package says.",
    "Add the peas for the last 3 minutes of cooking.",
    "Drain, keeping 1/2 cup of the water. Stir in butter, parmesan and a splash of the water until creamy."]),
 "Pea and mint salad": ("10 min", ["peas", "lettuce", "mint", "olive oil", "lemon"], [
    "Cook the peas in boiling water for 2 minutes, then rinse with cold water.",
    "Chop a few mint leaves and tear the lettuce.",
    "Toss everything with olive oil, lemon juice and salt."]),
 # Spinach
 "Spinach and egg scramble": ("10 min", ["spinach", "eggs", "butter"], [
    "Melt butter in a pan and add two handfuls of spinach; stir until wilted.",
    "Pour in 2–3 beaten eggs and stir gently over low heat.",
    "Take off the heat while the eggs are still soft; season with salt."]),
 # Carrots
 "Roasted carrots with honey": ("25 min", ["carrots", "honey", "olive oil"], [
    "Heat the oven to 425°F. Peel the carrots and cut them in half lengthwise.",
    "Toss with olive oil and salt and roast 15 minutes.",
    "Drizzle with honey, toss and roast 5 more minutes until caramelized."]),
 "Carrot soup": ("30 min", ["carrots", "onion", "broth", "butter"], [
    "Chop 1 onion and 1 lb carrots. Cook the onion in butter for 5 minutes.",
    "Add the carrots and 4 cups broth; simmer 20 minutes until soft.",
    "Blend until smooth and season with salt."]),
 # Lettuce / radishes
 "Simple garden salad": ("10 min", ["lettuce", "radishes", "carrots", "olive oil", "vinegar"], [
    "Wash and tear the lettuce. Slice the radishes thin and grate the carrot.",
    "Whisk 3 parts olive oil with 1 part vinegar and a pinch of salt.",
    "Toss the vegetables with the dressing just before eating."]),
 "Lettuce wraps": ("15 min", ["lettuce", "chicken", "carrots", "soy sauce"], [
    "Cook chopped chicken in a hot pan with a little oil until no longer pink.",
    "Stir in grated carrot and a splash of soy sauce.",
    "Spoon the filling into big lettuce leaves and wrap."]),
 "Radish toast": ("5 min", ["radishes", "bread", "butter"], [
    "Toast a slice of bread.",
    "Spread with butter and cover with thin radish slices.",
    "Sprinkle with a pinch of salt."]),
 # Eggs
 "Herb omelet": ("10 min", ["eggs", "herbs", "cheese", "butter"], [
    "Beat 3 eggs with chopped fresh herbs and a pinch of salt.",
    "Cook in butter over medium-low heat, pulling the edges in as it sets.",
    "Add cheese, fold and serve."]),
 # Apples
 "Apple cinnamon oatmeal": ("10 min", ["apples", "oats", "milk", "honey", "cinnamon"], [
    "Dice one apple.",
    "Simmer 1/2 cup oats in 1 cup milk with the apple and a pinch of cinnamon for 5 minutes.",
    "Top with honey."]),
 "Apple and cheese plate": ("5 min", ["apples", "cheddar cheese", "walnuts"], [
    "Core and slice an apple.",
    "Slice some cheddar.",
    "Arrange with a handful of walnuts."]),
 # Artichokes
 "Steamed artichoke with lemon butter": ("40 min", ["artichokes", "butter", "lemon"], [
    "Cut off the stem and the top inch of the artichoke.",
    "Steam it over boiling water for 30–35 minutes, until a leaf pulls out easily.",
    "Melt butter with lemon juice. Pull off leaves, dip, and scrape the soft part with your teeth."]),
 # Green beans
 "Garlic green beans": ("10 min", ["green beans", "garlic", "olive oil"], [
    "Trim the ends of the beans.",
    "Cook in boiling salted water for 3 minutes, then drain.",
    "Fry sliced garlic in olive oil for 1 minute, add the beans and toss."]),
 "Green bean and potato salad": ("25 min", ["green beans", "potatoes", "onion", "olive oil", "vinegar"], [
    "Boil cubed potatoes for 12 minutes; add the beans for the last 4 minutes.",
    "Drain and let cool a little.",
    "Toss with thin-sliced onion, olive oil, vinegar and salt."]),
 # Bell peppers
 "Stuffed peppers": ("45 min", ["bell peppers", "beef", "tomatoes", "onion", "rice"], [
    "Heat the oven to 375°F. Cut the tops off 4 peppers and remove the seeds.",
    "Brown 1 lb ground beef with chopped onion; stir in chopped tomatoes and 1 cup cooked rice.",
    "Fill the peppers, stand them in a baking dish and bake 30 minutes."]),
 "Pepper and egg scramble": ("10 min", ["bell peppers", "eggs", "onion"], [
    "Cook sliced pepper and onion in a little oil for 5 minutes.",
    "Add 3 beaten eggs and stir until just set.",
    "Season with salt."]),
 # Blueberries
 "Berry yogurt bowl": ("5 min", ["blueberries", "yogurt", "honey"], [
    "Rinse the berries just before eating.",
    "Spoon yogurt into a bowl and top with the berries.",
    "Drizzle with honey."]),
 "Blueberry pancakes": ("20 min", ["blueberries", "eggs", "milk", "flour", "butter"], [
    "Whisk 1 cup flour, 1 tsp baking powder, 1 egg and 3/4 cup milk.",
    "Pour 1/4 cup batter into a buttered hot pan and drop in some blueberries.",
    "Flip when bubbles appear; cook 1 more minute."]),
 # Broccoli
 "Roasted broccoli": ("20 min", ["broccoli", "olive oil", "garlic"], [
    "Heat the oven to 425°F and cut the broccoli into florets.",
    "Toss with olive oil, garlic and salt.",
    "Roast 15–18 minutes until the edges are brown and crispy."]),
 "Broccoli cheddar soup": ("30 min", ["broccoli", "cheddar cheese", "onion", "milk", "broth", "butter"], [
    "Cook a chopped onion in butter for 5 minutes.",
    "Add chopped broccoli and 2 cups broth; simmer 15 minutes.",
    "Add 1 cup milk, blend partly, then stir in 1 cup grated cheddar until melted."]),
 # Cabbage
 "Crunchy coleslaw": ("10 min", ["cabbage", "carrots", "yogurt", "vinegar"], [
    "Slice the cabbage very thin and grate a carrot.",
    "Mix 1/3 cup yogurt with 1 tbsp vinegar and a pinch of salt.",
    "Toss everything and let it sit 10 minutes."]),
 "Cabbage and sausage skillet": ("25 min", ["cabbage", "sausage", "onion"], [
    "Brown sliced sausage in a large pan.",
    "Add sliced onion and half a cabbage, sliced.",
    "Cook 15 minutes, stirring, until the cabbage is soft and golden."]),
 # Cauliflower
 "Roasted cauliflower": ("25 min", ["cauliflower", "olive oil", "garlic"], [
    "Heat the oven to 425°F and cut the cauliflower into florets.",
    "Toss with olive oil, garlic and salt.",
    "Roast 20–25 minutes, turning once, until golden."]),
 "Cauliflower mash": ("20 min", ["cauliflower", "butter", "garlic", "milk"], [
    "Boil the florets with a garlic clove for 10–12 minutes until very soft.",
    "Drain well.",
    "Mash or blend with butter, a splash of milk and salt."]),
 # Cherries
 "Cherry yogurt parfait": ("5 min", ["cherries", "yogurt", "oats", "honey"], [
    "Pit and halve the cherries.",
    "Layer yogurt, cherries and oats in a glass.",
    "Finish with honey."]),
 # Corn
 "Grilled corn on the cob": ("15 min", ["sweet corn", "butter"], [
    "Pull off the husks and silk.",
    "Grill or boil the corn for 8–10 minutes, turning, until bright yellow.",
    "Brush with butter and sprinkle with salt."]),
 "Corn and tomato salad": ("10 min", ["sweet corn", "tomatoes", "onion", "herbs", "olive oil"], [
    "Cut the kernels off 2 cooked ears of corn.",
    "Chop the tomatoes, a little onion and the herbs.",
    "Mix with olive oil and salt."]),
 # Cucumbers
 "Cucumber yogurt salad": ("10 min", ["cucumbers", "yogurt", "garlic", "herbs"], [
    "Slice the cucumber thin.",
    "Mix yogurt with a little grated garlic, chopped dill or mint, and salt.",
    "Stir in the cucumber and chill until serving."]),
 "Cucumber tomato salad": ("10 min", ["cucumbers", "tomatoes", "onion", "olive oil"], [
    "Chop the cucumber and tomatoes into bite-size pieces.",
    "Slice a little onion very thin.",
    "Toss with olive oil and salt."]),
 # Eggplant
 "Roasted eggplant": ("30 min", ["eggplant", "olive oil", "garlic"], [
    "Heat the oven to 425°F. Cut the eggplant into 1-inch cubes.",
    "Toss with olive oil, garlic and salt.",
    "Roast 25 minutes until soft and browned."]),
 "Eggplant parmesan": ("50 min", ["eggplant", "tomatoes", "cheese", "bread crumbs", "eggs"], [
    "Heat the oven to 400°F. Slice the eggplant into rounds.",
    "Dip slices in beaten egg, then bread crumbs, and bake 20 minutes.",
    "Layer with crushed tomatoes and cheese in a dish and bake 20 more minutes."]),
 # Garlic
 "Garlic butter toast": ("5 min", ["garlic", "butter", "bread"], [
    "Mash a garlic clove with soft butter and a pinch of salt.",
    "Spread on bread.",
    "Toast or broil until golden."]),
 "Garlic roasted potatoes": ("35 min", ["garlic", "potatoes", "olive oil"], [
    "Heat the oven to 425°F. Cut the potatoes into chunks.",
    "Toss with olive oil, salt and whole garlic cloves.",
    "Roast 30 minutes, turning halfway, until crispy."]),
 # Grapes
 "Frozen grape snack": ("2 min", ["grapes"], [
    "Wash and dry the grapes.",
    "Freeze them on a plate for at least 2 hours.",
    "Eat straight from the freezer."]),
 "Chicken salad with grapes": ("15 min", ["grapes", "chicken", "yogurt", "onion"], [
    "Chop cooked chicken and halve the grapes.",
    "Mix with yogurt, a little chopped onion and salt.",
    "Serve on bread or lettuce."]),
 # Kale
 "Garlic sauteed kale": ("10 min", ["kale", "garlic", "olive oil"], [
    "Strip the leaves off the stems and tear them up.",
    "Fry sliced garlic in olive oil for 1 minute.",
    "Add the kale and a splash of water; cook 5 minutes until tender."]),
 "Kale and egg breakfast": ("10 min", ["kale", "eggs", "onion"], [
    "Cook chopped onion and kale in oil for 5 minutes.",
    "Make 2 wells and crack an egg into each.",
    "Cover and cook 3–4 minutes until the whites are set."]),
 # Basil / herbs
 "Fresh tomato basil pasta": ("20 min", ["herbs", "tomatoes", "garlic", "pasta", "olive oil"], [
    "Boil the pasta.",
    "Meanwhile chop the tomatoes and mix with garlic, olive oil, torn basil and salt.",
    "Toss the hot pasta with the tomatoes."]),
 # Horseradish
 "Horseradish beef sandwich": ("10 min", ["horseradish", "beef", "bread", "lettuce"], [
    "Mix grated horseradish with a spoon of yogurt or mayo.",
    "Spread on bread.",
    "Add sliced roast beef and lettuce."]),
 # Leeks
 "Potato leek soup": ("40 min", ["leeks", "potatoes", "butter", "milk", "broth"], [
    "Slice the leeks and wash them well. Cook in butter for 8 minutes.",
    "Add 1 lb cubed potatoes and 4 cups broth; simmer 20 minutes.",
    "Blend, stir in a splash of milk and season with salt."]),
 # Melons
 "Melon fruit salad": ("10 min", ["melons", "blueberries", "honey", "lemon"], [
    "Cut the melon into cubes.",
    "Mix with blueberries.",
    "Toss with a little honey and lemon juice."]),
 # Nectarines / peaches
 "Nectarine yogurt bowl": ("5 min", ["nectarines", "yogurt", "honey"], [
    "Slice a ripe nectarine.",
    "Put on top of yogurt.",
    "Drizzle with honey."]),
 "Grilled peaches with honey": ("10 min", ["peaches", "honey", "yogurt"], [
    "Halve the peaches and remove the pits.",
    "Grill or pan-cook cut side down for 4 minutes.",
    "Serve with yogurt and honey."]),
 "Peach smoothie": ("5 min", ["peaches", "milk", "yogurt"], [
    "Slice 2 peaches.",
    "Blend with 1/2 cup milk and 1/2 cup yogurt.",
    "Serve cold."]),
 # Okra
 "Roasted okra": ("20 min", ["okra", "olive oil"], [
    "Heat the oven to 425°F. Halve the okra lengthwise.",
    "Toss with olive oil and salt.",
    "Roast 15 minutes until browned (roasting keeps it from getting slimy)."]),
 "Okra and tomato stew": ("30 min", ["okra", "tomatoes", "onion"], [
    "Cook a chopped onion in oil for 5 minutes.",
    "Add sliced okra and chopped tomatoes.",
    "Simmer 20 minutes and season with salt."]),
 # Onions
 "Caramelized onion toast": ("30 min", ["onions", "butter", "bread", "cheese"], [
    "Slice 2 onions thin and cook slowly in butter for 25 minutes, stirring often, until brown and sweet.",
    "Toast the bread.",
    "Top with the onions and a little cheese."]),
 # Plums
 "Plum oatmeal": ("10 min", ["plums", "oats", "milk", "honey"], [
    "Chop 2 plums.",
    "Cook 1/2 cup oats in 1 cup milk for 5 minutes.",
    "Stir in the plums and top with honey."]),
 # Potatoes
 "Roasted potatoes": ("35 min", ["potatoes", "olive oil", "garlic"], [
    "Heat the oven to 425°F. Cut the potatoes into chunks.",
    "Toss with olive oil, garlic and salt.",
    "Roast 30 minutes, turning halfway."]),
 "Potato and egg hash": ("25 min", ["potatoes", "eggs", "onion"], [
    "Cook small cubes of potato in oil for 15 minutes until crispy.",
    "Add chopped onion and cook 5 more minutes.",
    "Crack eggs on top, cover and cook until set."]),
 # Sweet potatoes
 "Baked sweet potato": ("45 min", ["sweet potatoes", "butter"], [
    "Heat the oven to 400°F. Poke the sweet potatoes with a fork.",
    "Bake 40–45 minutes until soft.",
    "Split open and add butter and a pinch of salt."]),
 "Sweet potato and black bean bowl": ("30 min", ["sweet potatoes", "black beans", "onion", "rice"], [
    "Roast cubed sweet potato at 425°F for 20 minutes.",
    "Warm the black beans with chopped onion.",
    "Serve over rice with the sweet potato."]),
 # Pumpkins
 "Pumpkin soup": ("40 min", ["pumpkins", "onion", "broth", "cream"], [
    "Peel and cube a small pie pumpkin.",
    "Cook with a chopped onion and 4 cups broth for 25 minutes.",
    "Blend and stir in a little cream."]),
 "Roasted pumpkin seeds": ("25 min", ["pumpkins", "olive oil"], [
    "Scoop the seeds out of the pumpkin and rinse off the strings.",
    "Dry, then toss with olive oil and salt.",
    "Bake at 325°F for 20 minutes until golden."]),
 # Rhubarb
 "Strawberry rhubarb crisp": ("45 min", ["rhubarb", "strawberries", "oats", "butter", "flour"], [
    "Heat the oven to 375°F. Chop 3 cups rhubarb and 2 cups strawberries; mix with 1/3 cup sugar.",
    "Rub together 1/2 cup oats, 1/2 cup flour, 1/3 cup sugar and 4 tbsp butter.",
    "Put the fruit in a dish, cover with the topping and bake 35 minutes."]),
 # Zucchini / squash
 "Zucchini and egg skillet": ("15 min", ["zucchini", "eggs", "cheese"], [
    "Slice a zucchini and cook in oil for 5 minutes.",
    "Pour in 3 beaten eggs.",
    "Cook until set and top with cheese."]),
 "Grilled zucchini": ("10 min", ["zucchini", "olive oil", "herbs"], [
    "Slice zucchini lengthwise.",
    "Brush with olive oil and salt.",
    "Grill or pan-cook 3 minutes per side; top with herbs."]),
 "Roasted butternut squash": ("40 min", ["squash", "olive oil", "honey"], [
    "Heat the oven to 400°F. Peel the squash, scoop the seeds and cut into cubes.",
    "Toss with olive oil and salt.",
    "Roast 30 minutes; drizzle with honey."]),
 "Butternut squash soup": ("45 min", ["squash", "onion", "broth", "cream"], [
    "Cook a chopped onion for 5 minutes.",
    "Add cubed squash and 4 cups broth; simmer 25 minutes.",
    "Blend and stir in a little cream."]),
 # Tomatoes
 "Tomato toast": ("5 min", ["tomatoes", "bread", "olive oil", "garlic"], [
    "Toast the bread and rub it with a cut garlic clove.",
    "Top with tomato slices.",
    "Drizzle with olive oil and sprinkle with salt."]),
 "Fresh tomato salad": ("10 min", ["tomatoes", "cucumbers", "onion", "herbs", "olive oil"], [
    "Chop the tomatoes and cucumber.",
    "Add thin-sliced onion and herbs.",
    "Toss with olive oil and salt."]),
 # Turnips
 "Roasted turnips and carrots": ("35 min", ["turnips", "carrots", "olive oil", "honey"], [
    "Heat the oven to 425°F. Cut turnips and carrots into chunks.",
    "Toss with olive oil and salt.",
    "Roast 30 minutes; drizzle with honey at the end."]),
}
