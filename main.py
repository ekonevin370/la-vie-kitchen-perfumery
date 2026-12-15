#!/usr/bin/env python3
"""Kitchen perfumery: an original inspired-by La Vie Est Belle recipe.

Uses only the publicly known notes: blackcurrant and pear on top;
iris, jasmine and orange blossom in the heart; praline, vanilla,
patchouli and tonka in the base. This is not the proprietary formula.
"""
import os
from pathlib import Path

# (ingredient, grams) -- fragrance materials, then the carrier.
INGREDIENTS = [
    ("blackcurrant", 1.5),
    ("pear", 1.5),
    ("iris", 2.0),
    ("jasmine", 2.0),
    ("orange blossom", 1.5),
    ("praline", 2.5),
    ("vanilla", 3.0),
    ("patchouli", 1.0),
    ("tonka", 1.0),
    ("perfumer's alcohol", 34.0),
]

ENTRY = """La Vie Kitchen Perfume (inspired-by, 50g total)
Top: blackcurrant oil 1.5g, pear oil 1.5g.
Heart: iris 2g, jasmine 2g, orange blossom 1.5g.
Base: praline 2.5g, vanilla 3g, patchouli 1g, tonka 1g.
Carrier: perfumer's alcohol 34g. Fragrance 16g + alcohol 34g = 50g.
1. Weigh all fragrance oils/extracts into a clean glass bottle; swirl 30 seconds.
2. Add the alcohol slowly, cap tightly, and shake gently for 1 minute.
3. Macerate in a cool, dark place 14 days, shaking daily; rest 2 more days, then spray-test and note any tweak for next batch.
Patch test first: dab a tiny amount on your inner elbow, wait 24 hours, and stop if redness or itching appears; avoid eyes and broken skin."""


def main() -> None:
    total = sum(grams for _, grams in INGREDIENTS)
    fragrance = sum(grams for name, grams in INGREDIENTS if "alcohol" not in name)
    assert abs(total - 50.0) < 1e-9, f"grams sum to {total}, not 50"
    assert abs(fragrance - 16.0) < 1e-9, f"fragrance sums to {fragrance}, not 16"
    # Every public note and its weighable amount must appear in the entry.
    for name, grams in INGREDIENTS:
        amount = f"{grams:g}g"
        assert name in ENTRY and amount in ENTRY, f"missing {name} {amount}"
    assert "Patch test" in ENTRY, "safety note missing"
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} chars; ingredients sum to {total:g}g]")


if __name__ == "__main__":
    main()
