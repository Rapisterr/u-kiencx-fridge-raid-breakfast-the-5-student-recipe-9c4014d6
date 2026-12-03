RECIPE = """Golden Oat-Egg Pancake with Cool Yogurt
Serves 1. 10 minutes, one pan.
Ingredients: 2 eggs; 40g oats; 60g frozen peas; 80g plain yogurt; 1 slice bread; 1 tsp oil; salt, pepper, chilli flakes.
Steps:
1. Beat eggs with oats, salt and pepper; rest 1 minute so the oats soften.
2. Heat oil in a pan on medium. Pour in the batter; scatter peas over the top.
3. Fry 3 minutes until the base is golden and crisp, then flip and cook 2 more minutes.
4. Toast the bread while the pancake fries. Slide the pancake onto the toast and spoon yogurt over it.
Protein: ~24g per serving.
"""

import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
