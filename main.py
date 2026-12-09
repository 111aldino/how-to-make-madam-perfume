"""Madam Moiselle perfume, DIY 'inspired by' recipe.

Writes one short recipe (275 characters, UTF-8) to /output/entry.txt.
Stdlib only, fully deterministic: the same text on every run.
"""

import os

RECIPE = (
    "Madam Moiselle DIY: 30ml perfumer alcohol + 2 drops each "
    "orange/mandarin/bergamot/orange blossom; 2 drops Turkish "
    "rose/jasmine/ylang ylang/mimosa; 1 drop patchouli/white "
    "musk/vanilla/vetiver/tonka/opoponax. Macerate 2 weeks dark, "
    "shake daily. Patch-test; keep off eyes/flame."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
