# Circuits

Facts come from the two learning guides and the SparkBlocks help pages unless marked **(inferred)**.

## How connections work

- Only the gold studs carry current. Plain studs and plain bricks don't.
- Contact is through spring pins under each block, so blocks connect by stacking. Side by side does nothing.
- Wire blocks connect their two end studs. Red and black are the same part electrically.
- Stacking a block on the same two rails puts it in parallel. End to end puts it in series.
- A plain brick sitting slightly high can lift a block off its contacts.

## Power

| | Battery Block | USB-C Power Block |
|---|---|---|
| Voltage | 3.7V nominal, 4.2V down to 3.0V | 5V |
| Size | 4x8 | 2x4 |
| Use for | Anything that moves, and motors | Things that stay put |

- Use one power source at a time. Never stack batteries.
- Never short + to -. If anything gets hot, disconnect it and stop using that block.

## Parts that need the right direction

- **LEDs:** + to +. Backwards just stays dark. The red/blue one works both ways and changes color.
- **Siren IC:** + and - go to power. SPKR and - go to the speaker. The speaker needs it.
- **Potentiometer:** match + and -. Load goes on OUT/WIPER. The useful range is small. Turn to full when testing a motor.
- **Remote block:** power and ground in one side, switched power and ground out the other.
- **Transistors:** a backwards transistor while the battery is charging can get hot and be ruined. Unplug the charger before wiring one.

Motors, switches, buttons, resistors, photoresistors, wires and crossovers can go either way. Flipping a motor reverses it.

## Limits to design around

- Two LEDs in series won't light on the battery. Use parallel.
- The remote toggles on and off. Any button does the same thing. No speed, steering or reverse.
- There is one remote block, so everything after it switches together.
- To reverse a motor, flip its polarity by moving it on the crossover or turning it around.
- A potentiometer or photoresistor before the Siren IC starves it and the sound goes strange.
- Resistors in the kit are 1K and up. Too much for running a motor. Use them for LEDs and transistor bases **(inferred)**.

## Circuits that work

- **Switched light:** battery + > switch > LED > wire > battery -
- **Motor on a switch:** battery + > switch > motor > wire > battery -
- **Motor with speed dial:** battery > switch > potentiometer, OUT > motor > battery -
- **Remote motor:** battery > remote block > motor
- **Siren on a button:** battery > button > Siren IC > speaker
- **Volume:** Siren IC > potentiometer > speaker
- **Lights and motor together:** put each branch in parallel across the battery, each with its own switch
- **Comes on in the dark:** NPN transistor + photoresistor + 1K resistor. Copy it from the Night Light, `docs/pdf/BC2001_Expansion_Kit_20261003.pdf` PDF pages 21 to 24.

## Reaching across a gap

Jumper wires plug into the N20 motors and the stud to wire blocks. Good for motors away from the battery. They wear out, so keep them clear of wheels and gears.

## Dead circuit

1. Press the block on and off five times, wiggling on the last one.
2. Press the whole build down, plain bricks too.
3. Test the block alone on the battery.
4. Check + and -.
5. Add blocks back one at a time.
