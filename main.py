#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake -- make.fun entry program.

Writes one classic banana pound-cake recipe to /output/entry.txt.
The recipe is a fixed text assembled from the sections below: the
same bytes on every run, standard library only, no clock, no
randomness, no network and no model calls.
"""

import os
import sys

TITLE = "One Pound, One Perfect Banana Cake"

INGREDIENTS = (
    "1 lb (454 g) flour; 1 lb (454 g) soft butter; 1 lb (454 g) sugar; "
    "1 lb (454 g) eggs (8 large); 1 lb (454 g) very ripe bananas, "
    "peeled, mashed; 2 tsp baking powder; 1/2 tsp salt; 1 tsp vanilla."
)

STEPS = [
    "1. Heat oven: 325°F (165°C). Butter and flour a 10-inch tube pan.",
    "2. Beat butter + sugar 4-5 min, pale and fluffy like frosting.",
    "3. Beat in eggs one by one (30 sec each); stir in banana, vanilla.",
    "4. Fold in flour, baking powder, salt until no dry streaks remain.",
    "5. Level batter; bake 65-75 min until golden, springy, skewer clean. "
    "Cool 15 min; turn out.",
]

CRUMB = (
    "Moist, fine crumb; warm banana-caramel aroma; "
    "banana-sweet throughout."
)

VARIATIONS = (
    "Variations: 1) Add 150 g toasted walnuts + 1 tsp cinnamon. "
    "2) Marble in 3 tbsp cocoa paste for chocolate swirls."
)

TIPS = (
    "Tips: Moist crumb: pull at moist skewer crumbs; residual heat "
    "finishes it. Even rise: room-temperature eggs in creamed butter "
    "trap air for a level lift. Banana flavour: black-skinned bananas "
    "give deeper sugars that survive baking."
)

MAX_CHARS = 1000


def build_recipe():
    """Assemble the entry text from its sections, one per line."""
    lines = [TITLE, INGREDIENTS]
    lines.extend(STEPS)
    lines.append(CRUMB)
    lines.append(VARIATIONS)
    lines.append(TIPS)
    return "\n".join(lines) + "\n"


def check_recipe(text):
    """Fail loudly if the text would miss the gate or the brief."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters")
    if not text.strip():
        raise ValueError("entry text is only white space")
    text.encode("utf-8")
    required = (
        "1 lb (454 g) flour",
        "1 lb (454 g) soft butter",
        "1 lb (454 g) sugar",
        "1 lb (454 g) eggs",
        "1 lb (454 g) very ripe bananas",
        "325°F",
        "165°C",
        "65-75 min",
        "Variations: 1)",
        "2) Marble",
        "Moist crumb",
        "Even rise",
        "Banana flavour",
    )
    missing = [fragment for fragment in required if fragment not in text]
    if missing:
        raise ValueError(f"entry text is missing: {missing}")


def write_entry(text):
    """Write the recipe to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv):
    if "--help" in argv or "-h" in argv:
        print("Usage: python3 main.py [--help]")
        print("Writes the banana cake recipe to /output/entry.txt.")
        return 0
    recipe = build_recipe()
    check_recipe(recipe)
    write_entry(recipe)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
