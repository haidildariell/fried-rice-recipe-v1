#!/usr/bin/env python3
"""Smoky Garlic-Butter Chicken Fried Rice.

Writes one complete fried rice recipe to /output/entry.txt
(and prints it). The recipe is fixed text: deterministic output.
"""

import os

RECIPE = """GARLIC-BUTTER CHICKEN FRIED RICE (2 servings)

RICE: 400g cold day-old rice.
SAUCE: 1.5 tbsp soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp sesame oil, 1 tsp sugar, 1/2 tsp pepper.
PROTEIN: 200g chicken thigh, diced; 2 eggs, beaten.
VEG: 100g peas & carrots, 60g corn; 4 garlic, sliced; 1 tbsp ginger; 3 spring onions; 1 chilli, sliced.

1. Wok HIGH 1 min till smoky; 2 tbsp oil in.
2. Chicken in one layer; sear 2 min, toss 1 min, set aside.
3. 1 tbsp butter in; garlic, ginger, onion whites, chilli, 30 sec.
4. Eggs in; scramble 30 sec; push aside.
5. Rice in; press flat, crisp 90 sec, toss 2 min.
6. Sauce round the hot edge; toss 1 min. Veg + chicken back; toss 1 min. Greens.

VARIATIONS: (1) Fiery: gochujang 1 tbsp + honey 1 tsp replace kecap manis. (2) Veggie: 150g smoked tofu + mushrooms replace chicken.

TIPS: (1) Day-old rice, chilled uncovered: dry grains fry, wet steam. (2) Wok smoking hot; never crowd. (3) Sauce down the hot edge, never on rice: separate, smoky, never soggy."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
