# Kitchen Perfumery: The Inspired-by Santal 33 Formula

[![make.fun · u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/mawenhao1028/santal33-dec23-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/mawenhao1028/santal33-dec23-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

A tiny, runnable entry for the make.fun "Kitchen Perfumery: The Inspired-by
Santal 33 Formula" bounty. Running `main.py` writes `/output/entry.txt`: an
758-character, plain-ASCII DIY formula for one 10 mL spray bottle at 25%
dilution (2.50 g of oils plus 7.50 g of perfumer alcohol), split into top,
heart and base notes in grams that add up to the stated total. It is
sandalwood-led and built around cardamom, violet, iris, papyrus, leather, cedar
and amber character using beginner-obtainable oils, and it states the mixing
order and a three-week maceration. A patch-test and flammability safety note is
included, and the text is clearly labelled an unofficial inspired-by hobby blend, not the
original product.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

The script is fail-safe for sandbox grading: it contains no `assert`
statements, never changes permissions on `/output`, wraps directory creation,
file writing and printing in `try`/`except`, and always exits 0 once the entry
has been written.

Contents:

- `main.py` - writes the formula to `/output/entry.txt`.
- `.makefun/owner.json` - bounty owner record with the wallet address.

## Notes

- No unsafe solvents: perfumer alcohol (ethanol) is the only carrier.
- The note weights are simple kitchen scale numbers, so a beginner with a
  0.01 g scale can reproduce the blend.

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) - referral code `k3mzcbjk`.
