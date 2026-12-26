# Block geometry and gold studs

Details needed to design a build stud by stud. This adds to `circuits.md` and `mechanics.md`.
Read from the official drawings unless marked **(inferred)**. Nothing here was measured on real blocks. Fix anything that turns out wrong.

## Sizes (general brick geometry)

- 1 stud = 8 mm. 1 plate = 3.2 mm tall. 1 brick = 3 plates = 9.6 mm tall.
- The hole in a technic brick is centered 5.8 mm above the bottom of the brick.
- Studs stick up about 1.7 mm.

## Where the gold studs are

Getting this wrong is the easiest way to design a build that can't work.

| Block | Gold studs |
|---|---|
| Battery, 4x8 | **Only 2.** Both are at the short end **away from** the USB-C port: one corner is +, the other is –. Nothing at the port end is live, even though + and – are printed there too |
| USB-C power, 2x4 | 4 corners. One short end is –, the other is +. The port is in the middle of a long side, so keep that side open |
| Wires, buttons, slide switches, resistors, photoresistors, 1x3 and 1x4 lights | The 2 end studs. Studs in the middle are plain |
| Motor N20, 2x4 | 2, side by side, at the end away from the shaft |
| Big motor R300, 4x4 | **Only 2,** at the two corners of one edge, like the speaker. The shaft points up from the round part, which sits a little away from that edge |
| Potentiometer, 2x4 | 4 corners. + and – go in along one long side. OUT and – come out along the other, and – passes straight through |
| Crossover, 2x4 | 4 corners. + and – trade sides from one end to the other |
| Remote block, 2x4 | 4 corners. Power goes in along one long side and out along the other. Its eye stands on the output side and faces back over the input side. Every button on the remote does the same thing: it switches the block on or off. So the remote alone can't steer |
| Transistor, 2x4 | 4 corners. Facing the side marked Emitter and Base: Emitter is on the left, Base on the right. Behind Emitter is X, which isn't used. Behind Base is Collector. NPN and PNP are the same color, so read the label |
| Siren IC, 2x4 | 4 corners. + and – at the ends of one long side, SPKR and – at the ends of the other. Looking from the power side toward the speaker side, + is on the left |
| Speaker, 4x4 | **Only 2,** at the two corners of one edge. The round part fills most of the top, so reach them with 1-wide wires |
| Stud to wire, 1x2 | 1, at one end. The wire hole is in the other end |

- Gold studs also connect through the bottom of the block. A wire block under the battery's gold corner works (the Night Light does this).
- One figure in the Expansion Learning Guide (Fig 15) seems to show blocks powered from the port end of the battery. All the other drawings disagree with it, so it's probably a mistake in the picture.
- The port end has 2 small holes for jumper wires, one on each side of the port. Unlike the studs there, the holes are live (Fig 16). The hole on the + side is + **(inferred)**.

**Proof for the battery:** Expansion Assembly Guide PDF pages 21, 22, 36 and 52, Intro Learning Guide page 5 Fig 1, Expansion Learning Guide page 16 Fig 16.

**Proof for the transistor, siren and speaker:** Expansion Assembly Guide PDF pages 21 to 24, `BC1175` PDF page 12 Fig 13, `BC1030` PDF pages 17 and 21.

### Getting power to both ends of a build

Since all the power starts at one end, carry it along with a row of wire blocks. Two wire blocks side by side don't connect. Join them with a third wire on top that covers one gold end of each. Quiz Buzzers shows this in steps 4 to 6.

## Motors, wheels and wires

- **N20 motor:** 2 bricks tall. Shaft center is 9.6 mm above the bottom. The shaft sticks out about 13 mm.
- The N20's 2 jumper holes are half way along one long side. The guides don't say which hole goes to which gold stud. Plan a test step, and let the builder swap the plugs.
- Which way the N20 turns for + and – is **(inferred)** from the Parade Float. Plan a test step for this too.
- **Orange pulley wheel:** about 24 mm across. With the thin tire, about 30 mm **(inferred)**.
- **Jumper wires:** the Conveyor uses 4 at once, so the set has at least 4. Lengths aren't given.
- **Wheels that spin freely:** put an orange wheel on a tan axle pin, like the Parade Float's trailer (steps 32 to 34). Use this when the left and right wheels must turn at different speeds.

## Big motor and fan blade

- To mount the blade: motor shaft, then gray axle connector, then blue axle pin, then the blade on the pin's round end.
- The blade has 7 fins and is about 49 mm across **(inferred)**. Keep bricks, wires and fingers clear of it.
- The motor runs either way around. Swapping + and – only changes which way it spins.

## Small things

- The red + blue light works either way around. The guides don't say which way gives red.
- Lights have a 100 ohm resistor built in, so they don't need one from the kit.
- The battery can fall asleep. Switch the circuit off and on to wake it.
- The kits also come with USB-C cables, which aren't in the inventory CSVs: BC1027 (20 cm, Intro) and BC1123 (Expansion).
- For the USB-C block, use a normal 5 V, 1 A supply. An adult should plug it in and unplug it.
- The remote has a coin cell. It is very dangerous if swallowed, so keep the cover closed tight.
