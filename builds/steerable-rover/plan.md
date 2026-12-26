# Steerable Rover

**Status:** untested. Fit, wiring and part counts were checked by computer. Nobody has built it yet.

**What it does:** A rover with two motors, driven by a two-button controller on wires. Both buttons go forward. One button turns. It can't reverse.

**Size:** rover about 12 long x 10 wide x 7 tall. Controller about 5 x 8, in studs

**Based on:** new. The jumper wire idea is from the Conveyor (`docs/pdf/BC2001_Expansion_Kit_20261003.pdf`, PDF pages 31 to 44).

**Instructions:** [`booklet.pdf`](booklet.pdf). It has the steps, so they aren't repeated here.

**Uses both motors, both buttons and the battery,** so the other battery builds have to come apart first.

## Circuit

- **Left motor:** battery + > blue button > green jumper > left motor > battery –
- **Right motor:** battery + > red button > red jumper > right motor > battery –

The two motors share one black jumper back to –. It uses all 4 stud-to-wire blocks and 3 jumper wires.

## What to check while building

- **Step 7:** the wheels spin without rubbing.
- **Steps 14 and 15:** each button turns only its own wheel, and both go forward.

## Not sure about

1. **Wheels straight on the motor shafts.** The shaft is only about 13 mm long, so they may slip or fall off.
2. **Jumper wire length.** Not given in the guides. If they're short, the driver has to stay very close.
3. **Which motor hole is which.** Not in the guides, so step 15 has the builder swap the plugs if needed.
4. **Direction.** If both wheels go backward, page 12 says how to turn the battery around.
5. **Grip** of the thin tires on a smooth floor.

## If it doesn't work

See the fix-it page (12) in the booklet.

## Build notes

What happened when we built it.
