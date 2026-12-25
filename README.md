# SparkBlocks

Everything Claude needs to plan builds with our SparkBlocks.

Open this folder in Claude Code and say:

> create a plan to build a motorcycle

You get a plan in `builds/motorcycle/` that only uses parts we have.

**Kits we own:** Intro to Circuits Kit and Expansion Kit, one of each.

## What's here

- **inventory/**: every block, brick, gear and wheel, with counts
- **reference/**: how the circuits and mechanics work, plus where the official docs disagree
- **docs/**: SparkBlocks guides, assembly booklets, help articles and product info
- **builds/**: our plans
- **scripts/parts.py**: looks up parts and checks a plan against inventory

## Keep the inventory right

- **Own another kit?** Change `qty_owned` in `inventory/kits.csv`.
- **Using other bricks?** Add them to `inventory/extras.csv`.
- **Lost a part?** Add it to `inventory/extras.csv` with a negative qty.

The four theme kits have electronics counted but their bricks aren't typed up yet. Their parts pages are in `docs/images/`.

The PDFs and photos belong to SparkBlocks. Keep this repo private.
