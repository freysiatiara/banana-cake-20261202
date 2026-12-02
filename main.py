"""One Pound, One Perfect Banana Cake.

Writes the winning recipe text to /output/entry.txt.
Stdlib only. Plain open/write, output mode 0644.
"""

import os

ENTRY = """One-Pound Banana Cake
1 lb (454 g) each: plain flour, unsalted butter, caster sugar, eggs (about 9 large), very ripe bananas (about 4, peeled). Plus 2 tsp baking powder, 1 tsp bicarb, 1 tsp vanilla, pinch of salt.
Heat oven to 175°C (350°F). Grease and line a 23×13 cm loaf tin. Brown butter until amber and nutty; cool 10 min. Mash the bananas with the vanilla. Beat butter + sugar 3 min until pale; add eggs one at a time. Fold in bananas, then flour, baking powder, bicarb, salt — stop when no flour shows. Bake 60–70 min until a skewer comes out clean and the top springs back. Cool 10 min in the tin, then on a rack.
Moist golden crumb, toffee-banana aroma in every bite.
Variations: 1) 100 g dark-chocolate chunks + walnuts. 2) Cinnamon swirl, brown-sugar crumble top.
Tips: 1) Black-spotted bananas only; underripe stay bland. 2) Stop at the first streak-free spoonful — overmixing kills the rise and toughens the crumb. 3) Weigh peeled bananas to 454 g — moist crumb, never soggy."""

OUT_PATH = "/output/entry.txt"


def main():
    # Gate self-check: the sealed scorer only accepts 1-1000 chars of
    # non-whitespace UTF-8 text. Fail loudly here, never ship an invalid entry.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 1000, "entry length %d outside gate" % len(text)
    assert text.strip(), "entry is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
