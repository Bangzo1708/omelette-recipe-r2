#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — entrypoint.

Writes the chosen recipe (Golden Mushroom & Smoked Cheddar Omelette)
to /output/entry.txt. Deterministic, stdlib only, no network, no random,
no wall-clock use. The gate (1-1000 characters) is enforced hard: the
program exits non-zero if the text violates it.
"""

import os
import sys

RECIPE = """GOLDEN MUSHROOM & SMOKED CHEDDAR OMELETTE (serves 1)

3 large eggs, 1 tbsp cream, 100 g mushrooms (sliced), 40 g smoked cheddar (grated), 1 tbsp butter, 1 tsp fresh thyme, salt, pepper.

1. Whisk eggs, cream, salt and pepper for 20 seconds, just until blended.
2. Melt butter in a 20 cm non-stick pan over medium heat, 30 seconds until foaming. Add mushrooms and thyme; cook 2 minutes until golden.
3. Pour in the eggs. Stir gently for 20 seconds over medium-low heat, then leave to set for 30 seconds.
4. Scatter cheddar on one half, fold, slide onto a warm plate after 15 seconds; the centre should still glisten.

VARIATIONS: (1) Truffle Parmesan - 30 g Parmesan instead of cheddar, a few drops of truffle oil. (2) Kimchi Cheddar - 60 g chopped kimchi instead of mushrooms, squeezed dry.

TIPS: (1) Keep medium-low heat once the eggs go in - high heat makes rubber. (2) Take the pan off the heat 15 seconds early; carry-over heat finishes it. (3) Warm the plate so it stays fluffy and golden.
"""

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.stderr.write(
            "gate failed: entry is %d characters, must be %d-%d\n"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
        return 1
    if not text.strip():
        sys.stderr.write("gate failed: entry is blank\n")
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
