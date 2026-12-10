"""Crimson Ember — a home Baccarat Rouge 540 recipe.

Writes one DIY recipe to /output/entry.txt: an original inspired-by blend
built from the public notes (saffron + jasmine top, amberwood + ambergris
heart, fir balsam + cedar + sugar cane + ambroxan + oakmoss base), with
materials and where to buy them, proportions in drops, mixing order,
dilution to a wearable 20% EDP, a 4-week maceration, and wear/store notes.
"""

from pathlib import Path

# 994 characters, 1000 bytes: inside the 1-1000 gate.
RECIPE = (
    "CRIMSON EMBER \u2014 a home Baccarat Rouge 540, inspired by its public "
    "notes (original blend, not the commercial formula).\n"
    "\n"
    "BUY: saffron absolute 10%, jasmine sambac absolute, ambroxan 10%, "
    "amberwood, ambergris tincture 3%, fir balsam absolute, cedarwood "
    "Virginia, oakmoss absolute 10% (low-atranol), ethyl maltol 10% "
    "(sugar-cane sweetness), perfumer's alcohol \u2014 perfumery suppliers "
    "(Perfumer's Apprentice, Creating Perfume) or Etsy.\n"
    "\n"
    "CONCENTRATE (10 ml): mix base first, in this order \u2014 fir balsam 12 "
    "drops, cedarwood 14, oakmoss 6, amberwood 16, ambergris 10, ambroxan "
    "24, jasmine 10, saffron 12, ethyl maltol 10. Top up with perfumer's "
    "alcohol to 10 ml (86 drops). Swirl gently.\n"
    "\n"
    "MACERATE 4 weeks in dark glass, cool and dark; swirl weekly. Ready "
    "when the sharp saffron edge softens and the amber smells round, not "
    "raw.\n"
    "\n"
    "WEAR: dilute 2 ml concentrate + 8 ml perfumer's alcohol = 20% EDP. 2 "
    "sprays on pulse points; 8+ hours. STORE: dark bottle, cool cupboard, "
    "up to a year. Patch-test first."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    assert text.strip(), "entry is blank"
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
