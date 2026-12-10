"""Sauvage at Home: One DIY Recipe - make.fun entry.

Writes one DIY recipe (712 characters, gate allows 1-1000) that recreates
the Dior Sauvage scent at home from its public notes: Calabrian bergamot
on top, Sichuan pepper, lavender and star anise in the heart, ambroxan
and vanilla at the base. The recipe gives measurable proportions for a
30 ml EDP at 13% concentrate (3.9 ml of aromatics in 30 ml total), the
order of mixing, a 4-week maceration, the dilution that sets the final
concentration, and the safety notes a home blender needs: a patch test,
flammable alcohol, ventilation and storage. Stdlib only, no network,
deterministic.
"""

import os

RECIPE = (
    "SAUVAGE AT HOME \u2014 30 ml EDP, 13% concentrate.\n"
    "Blend in a 30 ml amber glass bottle: bergamot EO 0.9 ml, Sichuan pepper EO 0.3 ml, "
    "lavender EO 0.6 ml, star anise EO 0.3 ml, ambroxan 0.15 g pre-dissolved in 1.5 ml warm "
    "perfumer's alcohol, vanilla absolute 0.3 ml.\n"
    "Top up with 26.1 ml perfumer's alcohol (96%), cap and shake 30 seconds.\n"
    "Macerate 4 weeks in a cool dark cupboard, shaking twice a week; chill 24 h, filter "
    "through coffee paper, rest 48 h.\n"
    "Wear: 2 sprays \u2014 bergamot first, pepper-lavender heart, ambroxan-vanilla drydown.\n"
    "Safety: patch-test on inner arm 24 h before wearing; never spray near flame or on broken "
    "skin; work ventilated, away from ignition; label and store upright, out of children's reach."
)

# Enforce the gate locally: the recipe must be 1-1000 characters of UTF-8 text.
assert 1 <= len(RECIPE) <= 1000, "entry must be 1-1000 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
