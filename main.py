#!/usr/bin/env python3
"""Writes a short DIY perfume recipe in the spirit of Coco Mademoiselle."""
import os

LINE = ("Coco-inspired home blend (10 ml): 7 ml perfumer's alcohol + 1 ml jojoba. "
        "Top: 6 drops Sicilian orange, 4 bergamot. Heart: 5 rose, 4 jasmine, 2 lychee fragrance oil. "
        "Base: 4 patchouli, 2 vetiver, 3 vanilla, 2 white musk. Add base first, then heart, then top; "
        "shake, rest 14 days in the dark, shaking daily, then top up with alcohol. Patch-test first; inspired-by, not the original formula.")

assert 1 <= len(LINE) <= 800 and "\n" not in LINE

def bottle_the_blend():
    # Base first, heart second, top last — then fourteen days of patience.
    os.makedirs("/output", exist_ok=True)
    recipe_path = "/output/entry.txt"
    with open(recipe_path, "w", encoding="utf-8") as recipe:
        recipe.write(LINE)
    print(f"copycat recipe bottled, {len(LINE)} characters, rest 14 days")

def main():
    bottle_the_blend()

if __name__ == "__main__":
    main()
