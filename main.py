"""Pitch the 1 kg High-Protein Pizza — tournament winner.

Tournament: 8 candidate one-liners, pairwise elimination on the judge
brief (subject first, then concrete protein, selling the eating,
practical for a home cook, tight and vivid). Winner formula: concrete
detail + imaginable scenario + twist/escalation at the end.

Winner: "Tonight, bake the kilo that eats like a cheat meal and counts
like a meal plan" — it answers the judge's "bake tonight" framing,
names the protein carriers with amounts (200g Greek yoghurt in the
dough, 300g chicken breast, 120g mozzarella), sells the eating
("crispy crust, cheese that pulls for days"), stays practical
(15 minutes at 220C, shop-bought ingredients, home oven), and closes
with the escalation "zero protein powder in sight".

Protein math (believable, no powder): 200g Greek yoghurt ~20g +
300g chicken breast ~93g + 120g mozzarella ~26g + dough ~10g = ~149g,
claimed conservatively as 140g for the whole kilo.

Kept short (~300 characters) so the size tie-break (smaller text wins
an exact Judge-win-rate tie) also favours this entry.
"""

import os

ENTRY = (
    "Tonight, bake the kilo that eats like a cheat meal and counts like a meal plan: "
    "200g Greek yoghurt in the dough, 300g chicken breast, 120g mozzarella, tomato, oregano "
    "\u2014 15 minutes at 220\u00b0C. 140g of protein, a crispy crust, cheese that pulls for days, "
    "and zero protein powder in sight."
)


def main():
    # Gate mirror: entry must be 1-600 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 600 and ENTRY.strip(), "entry violates gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
