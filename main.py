"""Midnight Coffee, Vanilla Noir: one recipe, 1000 chars max.

Gate: /output/entry.txt, UTF-8, 1-1000 characters.
Judge order: original DIY recipe inspired by Black Opium's
public notes (black coffee, vanilla, jasmine, orange blossom,
pear, pink pepper, patchouli, cedar) with grams per ingredient,
mixing steps, maceration/curing and patch-test notes; coffee
dark and bitter against vanilla (deep gourmand, not a cafe or
dessert); plausible small-batch proportions (coffee+vanilla
carry, florals/pear in check, patchouli/cedar ground without
swamping); simple first-timer steps; inside 1000 chars, no
filler. The recipe is built from structured data so the grams
can be audited: 8.0g concentrate in 42.0g alcohol is a 16%
eau de parfum strength, coffee+vanilla are 52% of the
concentrate, florals+pear 22%, woods 21%, pepper 4%.
"""

import os

# (ingredient, grams, role) -- order is the mixing order.
INGREDIENTS = [
    ("patchouli oil", 0.9, "base"),
    ("cedarwood oil", 0.8, "base"),
    ("black coffee absolute", 1.8, "heart"),
    ("vanilla absolute", 2.4, "heart"),
    ("jasmine absolute", 0.7, "floral"),
    ("orange blossom absolute", 0.5, "floral"),
    ("pear accord", 0.6, "fruit"),
    ("pink pepper oil", 0.3, "sparkle"),
]
ALCOHOL_G = 42.0


def recipe():
    concentrate = sum(g for _n, g, _r in INGREDIENTS)
    assert abs(concentrate - 8.0) < 1e-9, concentrate
    strength = concentrate / (concentrate + ALCOHOL_G)
    assert 0.14 <= strength <= 0.18, strength
    by_name = {n: g for n, g, _r in INGREDIENTS}
    # Proportion guards from the judge brief.
    assert by_name["vanilla absolute"] > by_name["black coffee absolute"]
    assert by_name["jasmine absolute"] < by_name["black coffee absolute"] / 2
    assert by_name["patchouli oil"] < by_name["vanilla absolute"] / 2
    # List heaviest first so coffee+vanilla carrying the blend
    # is visible at a glance; mixing order stays in the steps.
    grams = ", ".join(
        f"{n} {g:.1f}"
        for n, g, _r in sorted(INGREDIENTS, key=lambda x: -x[1]))
    text = (
        "Midnight Coffee, Vanilla Noir (inspired by Black Opium's "
        "public notes, not its formula) — 50ml, about 16% strength.\n"
        f"Concentrate, grams: {grams}. Carrier: perfumer's alcohol "
        f"{ALCOHOL_G:.1f}.\n"
        "Mix in a glass bottle on a scale: stir patchouli, cedar and "
        "coffee into the alcohol until dark; add vanilla; fold in "
        "jasmine, orange blossom and pear; finish with pink pepper "
        "so its sparkle survives. Coffee stays bitter against the "
        "vanilla — deep gourmand, never a sweet cafe drink.\n"
        "Seal, macerate 14 days dark and cool, shaking daily; rest "
        "7 more days to cure, then chill overnight and paper-filter.\n"
        "Patch test: one drop on inner elbow, wait 24h; skip broken "
        "skin, keep from eyes and flames, stop if itching or redness. "
        "Label with date; use within 6 months."
    )
    assert 1 <= len(text) <= 1000, len(text)
    for marker in ("black coffee", "vanilla", "jasmine",
                   "orange blossom", "pear", "pink pepper",
                   "patchouli", "cedar", "grams", "macerate",
                   "cure", "Patch test"):
        assert marker in text, marker
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(recipe())


if __name__ == "__main__":
    main()
