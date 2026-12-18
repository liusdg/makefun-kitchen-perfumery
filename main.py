#!/usr/bin/env python3
"""Entry: Kitchen Perfumery - An Inspired-by Libre Recipe.

Writes a beginner-friendly DIY perfume recipe inspired by Libre's public notes.
"""
import os

RECIPE = (
    "Inspired-by Libre kitchen perfume (one 10 ml bottle). "
    "In grams: 3 g jojoba oil, 2 g fractionated coconut oil, "
    "top 0.15 g lavender + 0.10 g mandarin + 0.08 g blackcurrant + 0.06 g petitgrain, "
    "heart 0.12 g lavender + 0.10 g orange blossom + 0.06 g jasmine, "
    "base 0.10 g vanilla + 0.08 g cedar + 0.05 g musk + 0.02 g ambergris tincture. "
    "Mix oils and notes in a small glass, stir 90 seconds, then pour into the bottle. "
    "Macerate 72 hours in a cool dark cupboard, shaking once a day. "
    "Safety: patch-test on the inner wrist for 24 hours; dilute if irritation occurs. "
    "An original interpretation, not Libre's proprietary formula."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    return RECIPE.strip()


def char_count():
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
