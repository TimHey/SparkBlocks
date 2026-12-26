# Police Car

**Status:** untested. Fit, wiring and part counts were checked by computer. Nobody has built it yet.

**What it does:** One press on the remote starts the motor, the siren and the color changing light on top. Another press stops them. The headlights come on by themselves in the dark, even when the car is parked. It drives forward only. It can't steer or reverse.

**Size:** 16 long x 6 wide x about 9 tall, in studs. Six wheels.

**Based on:** belt drive from the Spark Racer, which comes from the Parade Float. The light sensor idea is from the Night Light (`docs/pdf/BC2001_Expansion_Kit_20261003.pdf`, PDF pages 21 to 24), but here the lights sit before the transistor and the resistor is 47K. The body is new.

**Instructions:** [`booklet.pdf`](booklet.pdf). It has the steps, so they aren't repeated here.

**Uses the battery, the remote, a motor and both slide switches,** so the other battery builds have to come apart first.

## Circuit

- **Headlights:** battery + > light switch > both lights side by side > transistor (collector to emitter) > battery –
- **Light sensor:** light switch > 47K resistor > transistor base > photoresistor > battery –
- **Police light:** battery + > remote block > rainbow light > battery –
- **Siren:** battery + > remote block > Siren IC > battery –, with the speaker on SPKR and –
- **Motor:** battery + > remote block > engine switch > motor > battery –. The motor's back gold stud is + and its front one is –, which is forward. Its rod and the belt are on the car's right side.

The green stud-to-wire block has no jumper wire in it. It only lifts the remote block's + up to the next layer.

In bright light the photoresistor pulls the base down and the headlights stay off. In the dark it stops pulling, and the 47K resistor turns the transistor on.

## What to check while building

- **Step 16:** the headlights come on when the sensor is covered, and go off in a bright room.
- **Step 23:** the remote starts and stops the siren and the police light, with the engine switch off.
- **Step 24:** the remote starts and stops the motor, and the bushing turns the right way.

## Not sure about

1. **How dark it has to be.** The photoresistor's values aren't in the guides. By calculation the lights switch at about 10K of sensor resistance. Page 19 shows how to swap in the 10K or 100K resistor.
2. **Motor, siren and light together through the remote block.** No official build in our two kits' booklets does this. The siren may wobble when the motor starts.
3. **Remote signal.** A small wall keeps the police light off the sensor. It also blocks the remote's eye below about 25 degrees from the front.
4. **Belt grip and motor direction.** The direction comes from the Parade Float drawings, not from a real motor. Page 19 shows how to twist the belt if the car drives backward.
5. **Color of the 1x2 lights.** The guide says white and the product page says red and green. The booklet says white. Any color works.

## If it doesn't work

See the fix-it page (20) in the booklet.

## Build notes

What happened when we built it.

**Dec 26 2026, before anyone built it:** the first version of this booklet had the motor's + and – the wrong way around, so the car would probably have driven backward. Steps 4, 5, 20 to 22, 24 and 26 changed. Don't mix pages from the two versions.
