#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour
to /output/entry.txt. Pure standard library, no network access,
fully deterministic.
"""

import os

ENTRY = """Ingredients: 1000 g high-protein flour, 12 g instant yeast, 100 g sugar, 15 g salt, 2 large eggs (about 100 g), 400 ml warm full-cream milk, 80 g soft butter. Dough about 1700 g, 28 pieces of 60 g.

1. Warm milk to 38C, stir in yeast and 1 tbsp sugar, rest 10 minutes to foam.
2. Mix all, knead 8-10 minutes until smooth, windowpane-ready.
3. Rest dough 10 minutes to relax the gluten.
4. Proof 60-90 minutes until doubled.
5. Shape 28 balls of 60 g, poke a hole in each.
6. Proof again 30-45 minutes until puffy.
7. Fry at 175C, 60-90 seconds a side, until golden, puffed and crisp.

Toppings: (1) Vanilla glaze: icing sugar, milk, vanilla; dip warm donuts. (2) Cinnamon sugar: roll warm donuts in sugar and cinnamon.

Tips: keep oil at 175C with a thermometer, fry a few at a time; cool oil makes greasy donuts. Rest dough 10 minutes after kneading and proof until truly doubled; high-protein flour needs time to relax and rise fully. Drain on a wire rack, glaze warm, store airtight to stay soft."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
