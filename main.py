#!/usr/bin/env python3
"""Golden Fridge-Raid Oat Frittata.

Writes the recipe to /output/entry.txt for make.fun's
Fridge Raid Breakfast bounty. Pure stdlib, deterministic,
no network, no reading outside the repo.
"""

import os

RECIPE = """Golden Fridge-Raid Oat Frittata
Serves 1 | 10 minutes | 1 pan | ~36g protein

Ingredients:
- 2 eggs
- 40g rolled oats
- 100g Greek yogurt
- 30g grated cheese
- 80g frozen peas and spinach
- 1 slice bread
- 1 tsp oil, 1/2 tsp smoked paprika, salt and pepper

Steps:
1. Whisk the eggs, oats, 60g of the yogurt, cheese, paprika, salt and pepper in a bowl. Rest 1 minute.
2. Heat the oil in a small pan on medium-high. Add the frozen peas and spinach and cook 1 minute until hot.
3. Pour in the egg-oat mix, spread flat, and cook 3 minutes until the edges set.
4. Flip or fold the frittata, cook 1 minute more, then slide onto a plate.
5. Toast the bread in the same hot pan, 1 minute a side.
6. Top the frittata with the remaining 40g yogurt, season well, and eat with the toast.

Crisp outside, soft and cheesy inside, cool yogurt on top — a proper breakfast from whatever was left in the fridge."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate check, same as the bounty scorer: 1-1000 chars, not only whitespace.
    text = RECIPE + "\n"
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Trailing newline: 894 chars of recipe + 1 newline = 895 chars total.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
