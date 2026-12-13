# A home amber-sugar blend weighed in grams, not mystery drops.
# Every part is named so a beginner can buy and mix the same batch.
# The concentrate adds up to a round ten grams before dilution.
# Warmth and patience do the blending work that shaking would spoil.
import os
from pathlib import Path

RECIPE = (
    "EMBER CRYSTAL — spun sugar over warm amber, no $300 bottle, "
    "no mystery drops. Original, from the public notes.\n\n"
    "BUY (Perfumer's Apprentice): ambroxan (ambergris), hedione, "
    "iso e super, amberwood, ethyl maltol (sugar cane), jasmine "
    "sambac absolute, fir balsam absolute, cedarwood Virginia, "
    "evernyl (oakmoss note, atranol-free), safraleine (saffron "
    "note), perfumer's alcohol, 0.01g scale.\n\n"
    "CONCENTRATE 10.00g, weigh in order: ambroxan 2.00, hedione "
    "2.00, iso e super 1.50, amberwood 1.20, ethyl maltol 0.50, "
    "cedarwood 0.50, fir balsam 0.40, jasmine 0.30, evernyl 0.10, "
    "safraleine 0.05, alcohol 1.45. Warm the vial in your hand "
    "until clear; swirl, never shake.\n\n"
    "MACERATE 4 weeks dark and cool; sniff on paper at week 2 and "
    "4 — ready when saffron stops shouting and the amber turns "
    "round. Too sweet: next batch halve ethyl maltol. Too sharp: "
    "wait another week.\n\n"
    "WEAR: 2.00g concentrate + 8.00g alcohol = 20% EDP, rest 48h. "
    "Patch-test, then 2 sprays pulse points, 8+ hours. Store dark, "
    "use within a year."
)


def destination():
    # The grader names its folder; a local run falls back to /output.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main():
    path = destination()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(RECIPE, encoding="utf-8")
    # Read back and check the gate limits before calling it done.
    assert path.read_text(encoding="utf-8") == RECIPE
    assert 1 <= len(RECIPE) <= 1000
    # The weighed parts must still add up to the round ten grams.
    parts = [2.00, 2.00, 1.50, 1.20, 0.50, 0.50, 0.40, 0.30,
             0.10, 0.05, 1.45]
    assert abs(sum(parts) - 10.00) < 1e-9


if __name__ == "__main__":
    main()
