#!/usr/bin/env python3
"""Donut Duel entry: Brown-Butter Glazed Brioche Donuts.

Writes the recipe text to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output), exactly as judged. Stdlib only,
deterministic, no network, no randomness.
"""

import os
from pathlib import Path

RECIPE = """Brown-Butter Glazed Brioche Donuts (makes 12)

Dough: 500g bread flour, 60g sugar, 10g instant yeast, 10g salt, 3 eggs, 180ml warm whole milk (40°C), 80g soft butter.
Glaze: 60g brown butter, 180g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch of salt.

1. Mix flour, sugar, yeast and salt. Add eggs and milk; knead 8 min until smooth.
2. Beat in the butter a spoonful at a time; knead 6 min more until glossy and elastic.
3. Cover and rise 1 hour at 24°C until doubled in size.
4. Roll 1.5cm thick; cut 9cm rounds with 3cm holes. Rest 30 min until puffy.
5. Heat oil in a deep pot to 175°C. Fry 90 seconds per side until deep golden.
6. Drain on paper and cool 10 min.
7. Whisk the glaze smooth, dip the tops and let set 15 min."""


def main() -> None:
    # Gate: UTF-8 text of 1-1000 characters, not only white space.
    # The recipe sits at 729 chars, so the full method and glaze fit
    # with room to spare; no trailing newline is added.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be blank"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly so the output is byte-identical on
    # every run and platform (no newline translation).
    (out_dir / "entry.txt").write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
