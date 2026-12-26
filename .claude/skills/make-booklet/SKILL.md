---
name: make-booklet
description: Design a SparkBlocks build stud by stud, check it by computer, and make a kid-friendly picture booklet (PDF) with step-by-step drawings. Use when asked for a booklet, picture instructions, an assembly guide or a PDF for a SparkBlocks build.
---

# Make a picture booklet

Use `plan-build` first to choose the idea, mechanism and circuit. This skill turns that plan into exact stud positions, checks them, and makes a booklet like the ones in `builds/*/booklet.pdf`. Look at one of those first to see the goal.

The scripts are in `tools/booklets/`. Read its `README.md` for setup and what each file does.

## 1. Get the facts

- Read `reference/block-geometry.md`, `reference/circuits.md` and `reference/mechanics.md`.
- **Before you place a block with gold studs, look at an official drawing of it.** Render the page from `docs/pdf/` and zoom in. Don't trust memory or an older script. We once drew the battery with gold studs at all 4 corners. It has 2, both at one end. Two booklets had to be redesigned.
- Check stock with `scripts/parts.py list`. Other builds may be using the battery, motors and buttons, so say if two builds can't exist at the same time.

## 2. Write the build as data

Copy the closest existing build (`car`, `quiz`, `traffic`, `rover`, `police`, `heli` or `tank`: data, checker, pictures, booklet) and change it. Every part gets a position in studs and plates, and a step number. Say in the file's first line which way is front, left and up.

## 3. Check it, then fix the design

The checker must cover:

- overlaps, support under every block, all one piece, stock
- the correct result for **every** mix of switches and buttons, with a list of what should be on
- no path from + to – without a load, after **every** step and with half-finished wiring
- the likely mistakes: a light turned around, two plugs swapped, the battery turned
- for moving builds: wheels, axles and plugs clear of bricks, and balance between the axles

Fix the design, not the checker. A checker only knows what you told it. If you correct a fact about a block, fix it in the drawing **and** every checker, and run them all again.

## 4. Draw the steps

One picture per step with new parts outlined in blue. Pick an angle where every new part can be seen. Turn the view if something is hidden, and tell the reader you turned it.

## 5. Write the words

- Short sentences and small words, for ages 8 and up. One idea per sentence.
- 1 to 4 kinds of new parts per step. Show them in a box with counts.
- Say where things go by something the reader can see: "the charging hole faces LEFT", "leave 1 empty stud".
- Say it when + and – matter, and when they don't.
- Put a test step right after each circuit is finished, with what to do if it fails.
- Include: cover, parts page, a note for the grown-up helper, safety box, steps, tests, how to play or drive, fix-it table, and a simple drawing of how the electricity flows.
- Say plainly that it's a new design nobody has built yet, until somebody has.

## 6. Proofread every page

Run `finish.py` and look at the page pictures, zoomed in enough to read. Check for: labels covering parts or other labels, text outside its box, arrows pointing at the wrong thing, counts that don't match the parts page, step and page numbers that moved, and colors that don't match the words. Fix, rebuild, and look again.

## 7. Save it

In `builds/<name>/` put `booklet.pdf`, `plan.md` (from `builds/_template/`) and `parts.csv`. Add the new build to `export_parts.py` so `parts.csv` comes from the data. Then run:

```
python3 scripts/parts.py check builds/<name>/parts.csv
```

After someone builds it, write what happened in `plan.md` and fix the booklet.

## 8. Report

Say what it does, what was checked and what wasn't, the riskiest part, and what to test first. Never say a build works because the checks pass.
