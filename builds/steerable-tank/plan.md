# Steerable Tank

**Status:** untested. Fit, wiring, balance and part counts were checked by computer. Nobody has built it yet.

**What it does:** a tank with a rubber band track on each side and one motor per track. It steers by running one track while the other rests. The booklet has two levels:

- **Level 1, remote, no wires (steps 1 to 18).** The slide switch on the tank runs the right track. The remote turns the left track on and off. Both tracks: straight. Right track only: turns left. It can't turn right, and the remote can't stop it.
- **Level 2, two buttons on jumper wires (steps 19 to 24).** Left button: turns left. Right button: turns right. Both: straight. Let go: stop.

Neither level can go in reverse.

**Why the remote can't do it all:** every button on the remote does the same thing. It switches one block on or off, and we have one of those blocks.

**Size:** about 115 mm long x 80 mm wide x 74 mm tall.

**Based on:** the motor direction and the free-spinning wheels come from the Parade Float (`docs/pdf/BC2001_Expansion_Kit_20261003.pdf`). The body, the wiring and the controller are new.

**Instructions:** [`booklet.pdf`](booklet.pdf). It has the steps, so they aren't repeated here.

**Uses the battery, both N20 motors and the remote,** so other builds that use those have to come apart first.

## Circuit

**Level 1**

- **Right track:** battery + > slide switch > right motor > battery –
- **Left track:** battery + > remote block > left motor > battery –

**Level 2** (the remote block comes off)

- **Left button:** battery + > left button > right motor > battery –
- **Right button:** battery + > right button > left motor > battery –

A motor rolls the tank forward when its back gold stud is + and its front one is –.

## What to check while building

- **Step 13:** the remote starts and stops the left track.
- **Step 16:** the slide switch runs the right track, then both tracks run together.
- **Step 24:** each button turns the tank the way it says.

## Not sure about

1. **Track grip.** The tracks are rubber bands. They may slip on the wheels or the floor.
2. **Motor direction.** It comes from drawings, not from a real motor.
3. **Turning power.** One motor has to drag the resting track sideways.
4. **Jumper wire length.** The guides don't give it. Use the longest ones.
5. **Remote signal.** The eye looks out of the back, so stand behind the tank.

## Safety

Take the remote block off before plugging in the Level 2 wires. If it stays on and the battery plugs are swapped, the battery can short. The booklet says this too.

## If it doesn't work

See the fix-it page (19) in the booklet.

## Build notes

What happened when we built it.
