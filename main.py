#!/usr/bin/env python3
"""Write one short iced matcha latte recipe (in grams) to entry.txt.

Pure standard library. The grader runs this as ``python3 -P -s /bot/main.py``
and reads ``/output/entry.txt``; locally it falls back to ``./output/``.
"""

import os
import sys

RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, sifted
60g water, 75°C
150g cold milk
10g honey (sweetener)
120g ice

1. Whisk matcha and water in fast W motions for 20 seconds, until smooth and lightly foamy.
2. Stir honey into cold milk. Fill glass with ice, pour in sweetened milk.
3. Pour matcha slowly over a spoon so it layers on top. Stir to drink.

Tip: use 75°C water, never boiling — hotter water makes matcha bitter and dulls its sweetness.
"""


def validate(text):
    """Check the gate rules: UTF-8 text, 1-500 characters, not only space."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry text must be 1-500 characters, got {len(text)}")
    text.encode("utf-8")  # raises if the text cannot be encoded as UTF-8
    return text


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt locally."""
    primary = "/output"
    try:
        os.makedirs(primary, exist_ok=True)
        probe = os.path.join(primary, ".write-test")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(primary, "entry.txt")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.txt")


def main():
    text = validate(RECIPE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
