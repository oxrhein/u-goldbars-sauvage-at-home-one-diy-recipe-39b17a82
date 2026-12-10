"""Sauvage at Home — DIY Eau de Parfum recipe generator.

Builds one complete 13% EDP recipe and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, no network
access, fully deterministic.
"""

import os


def aromatic_materials():
    """Each aromatic as (name, amount, unit), in blending order."""
    return [
        ("Bergamot essential oil", "0.9", "ml"),
        ("Sichuan pepper oil", "0.3", "ml"),
        ("Lavender essential oil", "0.6", "ml"),
        ("Star anise oil", "0.3", "ml"),
        ("Ambroxan", "0.15", "g"),
        ("Vanilla absolute", "0.3", "ml"),
    ]


def blending_steps():
    """Numbered method steps for the recipe body."""
    return [
        "Dissolve the ambroxan in the alcohol, then add the oils one by one, stirring gently.",
        "Seal and macerate 4 weeks in a cool, dark place; shake gently once a week.",
        "Chill, filter, and decant into a spray bottle.",
        "Rest the finished perfume 48 hours after filtering before first wear.",
    ]


def safety_block():
    """Safety notes, kept as a single paragraph."""
    return (
        "Safety: patch-test on skin before wearing; keep away from eyes "
        "and open flame; never apply on broken skin; store out of reach of children."
    )


def compose_recipe():
    """Assemble the full recipe text, one line per element."""
    parts = ["Sauvage at Home — DIY Eau de Parfum, 13% (30 ml bottle)", ""]
    parts.append("Fragrance oils:")
    for label, qty, unit in aromatic_materials():
        parts.append(f"- {label} — {qty} {unit}")
    parts.append("")
    parts.append("Base:")
    parts.append("- Perfumer's alcohol — 26.1 ml")
    parts.append("")
    parts.append("Method:")
    for idx, step in enumerate(blending_steps(), start=1):
        parts.append(f"{idx}. {step}")
    parts.append("")
    parts.append(safety_block())
    return "\n".join(parts) + "\n"


def main():
    recipe = compose_recipe()
    assert 1 <= len(recipe) <= 1000, f"recipe is {len(recipe)} chars, outside the 1-1000 gate"
    target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(recipe)


if __name__ == "__main__":
    main()
