# SparkBlocks

Everything Claude needs to plan builds with our SparkBlocks.

Open this folder in Claude Code and say:

> create a plan to build a motorcycle

You get a plan in `builds/motorcycle/` that only uses parts we have.

To get picture instructions too, say:

> make a booklet for the motorcycle

Seven builds already have one: [Spark Racer](builds/spark-racer/booklet.pdf), [Quiz Buzzers](builds/quiz-buzzers/booklet.pdf), [Traffic Light](builds/traffic-light/booklet.pdf), [Steerable Rover](builds/steerable-rover/booklet.pdf), [Police Car](builds/police-car/booklet.pdf), [Rescue Helicopter](builds/rescue-helicopter/booklet.pdf) and [Steerable Tank](builds/steerable-tank/booklet.pdf). They were checked by computer, but nobody has built them yet.

**Kits we own:** Intro to Circuits Kit and Expansion Kit, one of each.

## What's here

- **inventory/**: every block, brick, gear and wheel, with counts
- **reference/**: how the circuits and mechanics work, plus where the official docs disagree
- **docs/**: SparkBlocks guides, assembly booklets, help articles and product info
- **builds/**: our plans
- **scripts/parts.py**: looks up parts and checks a plan against inventory
- **tools/booklets/**: checks a build stud by stud and makes its picture booklet

## Keep the inventory right

- **Own another kit?** Change `qty_owned` in `inventory/kits.csv`.
- **Using other bricks?** Add them to `inventory/extras.csv`.
- **Lost a part?** Add it to `inventory/extras.csv` with a negative qty.

The four theme kits have electronics counted but their bricks aren't typed up yet. Their parts pages are in `docs/images/`.

The PDFs and photos belong to SparkBlocks. Keep this repo private.
