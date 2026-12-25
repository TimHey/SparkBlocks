# Motorcycle

**Status:** untested. Designed on paper from the official parts drawings.

**What it does:** Drives forward on two big tires. A rubber belt runs from the motor to the back wheel, like a chain. One switch turns on the motor and the headlight. Two small side wheels keep it from tipping. It goes straight only.

**Size:** about 20 long x 8 wide x 13 tall, in studs (16 x 6.5 x 10 cm)

**Based on:** Parade Float motor stack and belt (`docs/pdf/BC2001_Expansion_Kit_20261003.pdf`, PDF pages 3 to 6) and Cleanup Bot wheels (PDF page 54). The frame is new.

**Before you start:** charge the battery, then unplug it.

## How to read positions

- **Left and right** are from the rider's seat. The belt is on the left.
- **Frame studs** count 1 to 16 from back to front. Hole 1 is the back hole, hole 15 is the front hole.
- **Battery rows** count 1 to 8 from front to back. The end with the gold studs is the front, row 1.
- **Battery columns** are A, B, C, D from left to right.

```
 side view, front on the left

        ==o==        handlebars + headlight
       [MOTOR]
       [wires ]\__seat__tail
       [   BATTERY      ]
   ___/[  red bricks  ]\___
  ( O )==== frame ====( O )
              o
   front   side wheel   back
```

## Circuit

- **Motor:** battery > slide switch > motor > battery
- **Headlight:** two jumper wires from the motor's own wire holes, so it's in parallel with the motor

One battery, no transistor, always a load.

## Steps

### 1. Motor stack

This is the Parade Float stack from PDF pages 3 to 5, but **mirrored left to right**. Mirroring puts the belt on the left and the motor's wire holes at the front.

Parts:
- 1x `battery`
- 2x `wire-1x3-red`
- 2x `brick-1x3-black`
- 1x `motor-n20`
- 1x `half-bushing-yellow`
- 2x `wire-1x2-red`
- 1x `technic-brick-1x2-red`
- 1x `switch`

Do:
1. Turn the switch off.
2. Put one 1x3 wire on row 1, columns B to D.
3. Put the other 1x3 wire on column A, rows 1 to 3.
4. Fill rows 2 and 3, columns B to D, with the two black bricks. You now have a flat 3x4 layer.
5. Push the half bushing onto the motor shaft. Put the motor across rows 1 and 2, shaft pointing left, gold studs over column D.
6. On row 3, put a 1x2 wire on A and B, and the red 1x2 brick on C and D.
7. Put the switch on top of row 3, A to D.
8. Put the last 1x2 wire on column D, joining the switch (row 3) to the motor (row 2).

**Check:** slide the switch. The shaft should turn. Look at the shaft end from the left side:
- **Counterclockwise:** goes forward. The belt goes on normally in step 5.
- **Clockwise:** goes backward. Cross the belt into a figure 8 in step 5.

Turn it off and set it aside.

### 2. Frame

Parts:
- 2x `technic-brick-1x16-blue`
- 2x `technic-brick-1x6-red`
- 3x `plate-2x6-yellow`
- 2x `technic-brick-1x4-green`
- 1x `plate-2x6-yellow`
- 1x `plate-2x6-gray`

Do:
1. Lay the two blue beams side by side with a 4 stud gap. The frame is 6 studs wide.
2. Put a red 1x6 on top of each beam, on studs 6 to 11.
3. Lay three yellow 2x6 plates across the red bricks. They cover studs 6 to 11 and tie the sides together.
4. Under each beam, attach a green 1x4 below studs 7 to 10.
5. Put the last yellow plate and the gray plate across the bottom of the green bricks.

**Check:** the frame feels stiff and doesn't twist into a diamond.

### 3. Big wheels

Parts:
- 2x `wheel-rim-gray`
- 2x `large-tire-black`
- 1x `axle-8-black`
- 1x `axle-6-black`
- 1x `pulley-wheel-orange`
- 10x `half-bushing-yellow`

Do:
1. Put the tires on the rims.
2. **Back wheel:** hold a wheel between the beams at hole 1. Slide the 8 axle through. From left to right you want: bushing, orange pulley, beam, spacers, wheel, spacers, beam, bushing.
3. **Front wheel:** same at hole 15 with the 6 axle. No pulley and no outside bushings.
4. Use up to 4 bushings per wheel as spacers, split evenly on both sides. Use fewer if it's tight.

**Check:** both wheels spin freely when you flick them. If one drags, remove a spacer or leave a small gap.

### 4. Side wheels

Parts:
- 2x `axle-pin-smooth-tan`
- 2x `pulley-wheel-orange`

Do:
1. Push the round end of a tan pin into the middle hole of each green brick, from the outside.
2. Push an orange wheel onto each pin.

**Check:** set it on a table. The big tires should touch. The side wheels should just touch or sit slightly above. A small lean is fine.

### 5. Join them and add the belt

Parts:
- 1x `belt-yellow`

Do:
1. Press the motor stack onto the yellow plates, gold end to the front. The battery covers studs 5 to 12, so it hangs over by one stud at each end.
2. Loop the belt around the orange pulley on the back axle, then over the bushing on the motor shaft.
3. Slide the motor bushing out until the belt runs straight.

**Check:** hold the bike up and switch it on. The back wheel should turn so the bike would go forward. Then try it on the floor.

**Don't go on until it drives.** Everything after this is headlight and looks.

### 6. Handlebars and headlight

Parts:
- 1x `plate-1x8-yellow`
- 2x `brick-1x1-gray`
- 2x `stud-to-wire`
- 1x `technic-brick-1x2-red`
- 1x `led-warm-white`
- 1x `jumper-wires`

You only need 2 wires from the jumper set.

Do:
1. Put the 1x8 plate across the top of the motor on row 1, sticking out 2 studs on each side.
2. Put a gray 1x1 on each end for grips.
3. Put a stud to wire block at A and at D. The gold stud goes on the plate. The end with the wire hole hangs forward.
4. Put the red 1x2 between them on B and C.
5. Press the white LED across the top. Its gold ends must sit on the two gold studs.
6. Run a jumper wire from each stud to wire block to a wire hole on the front of the motor. They look like brake cables.

**Check:** switch on. If the motor runs but the light is dark, swap the two wires at the motor. Keep the wires on the front, away from the belt and tire.

### 7. Make it look like a motorcycle

Parts:
- 1x `slope-2x2-black`
- 6x `slope-2x1-red`
- 1x `tile-2x4-red`
- 4x `technic-brick-1x2-red`
- 2x `technic-brick-1x4-green`

Do:
1. **Tank:** on battery rows 4 and 5, put the black slope on B and C and a red slope on A and D. High side to the front.
2. **Seat:** red 2x4 tile across rows 6 and 7.
3. **Tail:** two red 1x2 bricks across row 8.
4. **Front fork, each side:** green 1x4 on beam studs 12 to 15. On top of it, a red 1x2 on studs 12 and 13, then a red slope on 14 and 15 facing forward.
5. **Back fender, each side:** a red slope on beam studs 4 and 5, high side to the front.

**Check:** spin both wheels again. Nothing should rub the tires or the belt.

## Not sure about

Most likely to need a fix first:

1. **Belt pull.** The shaft and axle are about 11.4 studs apart. The official conveyor stretches a belt across 14, so it should reach. A tight belt could slow the motor.
2. **Tire size.** The guides don't give it. I measured 5.3 to 6.2 studs across from drawings. The frame has room for that range, but side wheel height depends on it.
3. **Tire width.** It has to fit the 4 stud gap. It looks like it does.
4. **Balance.** The motor sits high. The side wheels are there for this.
5. **Overhanging wire blocks** in step 6 hold on by one stud plus the LED on top.

## If it doesn't work

- **Nothing happens:** press every block in the motor stack down hard, plain bricks too. Check the 1x2 wire on column D touches both the switch and the motor.
- **Motor runs, wheel doesn't:** the belt is slipping. Line up the bushing and pulley.
- **Motor strains or stops:** switch off. Look for a dragging tire, then too many spacers.
- **Big back tire spins in the air:** the side wheels sit too low. Take them off and test on a book edge, then tell Claude the gap.
- **Leans too much:** put the two `thin-tire-black` on the side wheels.
- **Goes backward:** cross the belt into a figure 8, or uncross it.

To charge it, lift the battery off if a plug won't fit past the back tire.

## Next version ideas

- Swap the switch for the remote block to start and stop it from across the room
- Siren on a button
- Red tail light. The red/blue LED can do red.

## Build notes

What happened when we built it.
