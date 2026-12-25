---
name: plan-build
description: Create a buildable plan for a SparkBlocks model using only the parts in this repo's inventory. Use when asked to plan, design or build anything with SparkBlocks, such as "create a plan to build a motorcycle".
---

# Plan a SparkBlocks build

1. **Load context.** Read `reference/circuits.md`, `reference/mechanics.md` and `reference/source-conflicts.md`. Run `python3 scripts/parts.py list`.
2. **Pick the features.** Decide what it does (moves, lights, sound, remote) and what makes it look like the thing. Make the call yourself and state it. Ask only if the answer would change the whole build.
3. **Find a proven mechanism.** Look for an official build that already does something close (table in `reference/mechanics.md`). Render those booklet pages and look at them. Reuse beats inventing.
4. **Place the big parts first.** The battery is 4x8 studs and usually sets the size. Then motor, driven axle, wheels. Then the frame. Then the look.
5. **Design the circuit.** Write it as a path from + to -. Check polarity, and check that gold studs actually touch at each joint.
6. **Write the files.** Copy `builds/_template/` to `builds/<name>/`. Fill in `plan.md` and `parts.csv`.
7. **Check it.** Run `python3 scripts/parts.py check builds/<name>/parts.csv` and fix every FAIL. Then add up the parts used in the steps and make sure they match `parts.csv`. The script can't see the steps.
8. **Report.** Say what it does, the riskiest joint or mechanism, and what to test first.

Split the steps into sub-assemblies with a test after each one. Always test the circuit on the table before building it in.

Don't claim a plan is proven. Stud positions and gear spacing are worked out on paper, so mark the ones you're unsure of.
