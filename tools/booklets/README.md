# Booklet tools

These scripts check a build on the computer and turn it into a picture booklet (PDF). They made the seven booklets in `builds/`.
The `make-booklet` skill in `.claude/skills/` explains the whole process. This page explains the files.

## Set up once

```
cd tools/booklets
python3 -m venv venv
venv/bin/pip install -r requirements.txt        # Windows: venv\Scripts\pip
```

Fonts come from the computer (Arial on Windows and Mac, Liberation or DejaVu on Linux). `fonts.py` finds them.

## The files

| | Spark Racer | Quiz Buzzers | Traffic Light | Steerable Rover | Police Car | Rescue Helicopter | Steerable Tank |
|---|---|---|---|---|---|---|---|
| Parts and positions | `car.py` | `quiz.py` | `traffic.py` | `rover.py` | `police.py` | `heli.py` | `tank.py` |
| Checker | `check.py` | `qcheck.py` | `tcheck.py` | `rcheck.py` | `pcheck.py` | `hcheck.py` | `kcheck.py` |
| Step pictures | `shots.py` | `qshots.py` | `tshots.py` | `rshots.py` | `pshots.py` | `hshots.py` | `kshots.py` |
| Booklet | `book.py` | `qbook.py` | `tbook.py` | `rbook.py` | `pbook.py` | `hbook.py` | `kbook.py` |

- `render.py` draws the blocks. It knows every part these seven builds use. A new kind of part needs a new drawing there.
- `book.py` also holds the shared page layout. The other booklets load the top half of it, up to the line `# ---- words for each step`. Don't rename that line.
- `export_parts.py` writes `parts.csv` from the build data.
- `finish.py` shrinks the PDF and makes a contact sheet to proofread.

## Rebuild one booklet

```
python qcheck.py                      # must end with ALL CHECKS PASS
python qshots.py                      # draws the pictures into qshots/
python qbook.py draft.pdf
python finish.py draft.pdf ../../builds/quiz-buzzers/booklet.pdf pages.png
python export_parts.py quiz
python ../../scripts/parts.py check ../../builds/quiz-buzzers/parts.csv
```

Drawing the pictures takes 10 to 30 seconds per booklet.

## How a build is written down

`x` and `y` are studs, `z` is plates (a brick is 3 plates tall). Every part has a kind, a name, a corner position, a size, a color and the step it is added in:

```python
part("wire", "Red wire 1x4", 1, 3, 6, 4, 1, 3, RED, 4)
#     kind    name           x  y  z  dx dy dz color step
```

Some kinds need more: lights have `plus` and `minus` studs, buttons and switches have an id, and stud-to-wire blocks have their `gold` stud.

## What the checkers look at

- No two blocks in the same place
- Every block rests on something, and the build is one piece
- Not more parts than the two kits have
- The right lights or motors come on for every mix of buttons and switches
- No short circuit after any step, or with any switch position
- Extra checks for moving builds, such as wheels hitting bricks and balance

They can't test clutch strength, motor power, belt grip or real wire lengths. Only building it can.
