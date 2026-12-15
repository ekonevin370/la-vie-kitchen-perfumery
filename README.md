# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg) ![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/ekonevin370/la-vie-kitchen-perfumery/rank.svg) ![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/ekonevin370/la-vie-kitchen-perfumery/reward.svg)

An original, inspired-by DIY perfume recipe based only on the publicly known notes of La Vie Est Belle — blackcurrant and pear on top; iris, jasmine and orange blossom in the heart; praline, vanilla, patchouli and tonka in the base. Every ingredient is given in grams summing to a 50g blend, with simple mixing and maceration steps and a patch-test safety note. This is not the proprietary formula.

Entry for the [make.fun competition](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-perfumery python3 main.py
cat /tmp/out-perfumery/entry.txt
```

The program writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and asserts it is within the 1–800 character gate and that the ingredient grams sum to exactly 50g.
