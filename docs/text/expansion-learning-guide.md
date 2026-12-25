# Expansion Kit Learning Guide v3.0

Text pulled from `docs/pdf/BC1175_Expansion_Kit_20260911.pdf`. Figures are only in the PDF.

## PDF page 1

AGE
 8+

Learning Guide
 Version 3.0

## PDF page 2

Welcome to the
Expansion Kit
Build, Experiment, Invent
If you completed the Intro to Circuits Kit, you already know how to light things up, spin
motors, and control electricity with buttons and switches. This Expansion Kit is your
next step, a deeper dive into how those parts work, how to combine them, and how to
use the new components in this set.

In the first guide, you followed step-by-step builds to learn the basics. In this one,
you’ll take the lead: experimenting, swapping parts, and inventing your own circuits.
You now have the tools to explore light, sound, motion, and logic on your own, just like
real engineers do. Of course, we’ve included some sample builds to get you started.

Before You Begin: Parts You Already Know
Some of the components in this kit, like the photoresistor, push button, and switch,
also appeared in your Intro to Circuits Kit. You can refer back to that guide if you need a
refresher on how they work.

In this book, we’ll build on that foundation and explore new components that unlock
even more ways to control electricity.

 Figure 1

 Figure 2

 2

## PDF page 3

Project 1:
USB-C Power Block
The USB-C Power Block is a smaller plug-in power source that replaces the battery
when you want constant power from a wall or computer. Like the Battery Block, it
sends energy through its gold connector studs, but it has no internal battery. Instead,
it draws electricity directly from a USB-C cable and adapter.

 Never short the USB-C Power Block studs; always use a load
 such as an LED, resistor, or motor.

 See Page 21 for additional warnings.

 Figure 3

How It’s Different
The USB-C Power Block provides a steady 5 volts, the standard output of USB power.
By comparison, the Battery Block has a nominal voltage of 3.7 V, and outputs between
4.2 V and 3.0 V as it discharges.

That small increase in voltage for the USB-C power block gives you the chance to try
new experiments (like running multiple LEDs in series) that were not possible before.

USB adapters can also vary in total power output, measured in watts (W), which equals
voltage × current (P = V × I). Depending on your charger, a USB source might deliver
anywhere from 2.5 W to 15 W, most often around 10 W. The Battery Block, while lower
in voltage, can supply more current and is often better for high-power parts such
as motors.

How It Works
When connected to a USB-C charger, power
flows straight through the block to your circuit.
It functions the same way as your Battery
Block but in a smaller 2 × 4 brick size instead of
the 4 × 8 battery size.

 3

## PDF page 4

Try this: USB-C Power Block
Connect the USB-C Power Block to an LED, plug in a USB-C cable, and watch your
circuit power up.

(If the red LED flashes and then dims, that means your USB source is limiting current.
Compare the result with your Battery Block to see the difference!)

 Figure 4

Next, try something new:
Can the 5 V USB-C Power Block light two
LEDs in series?

In the Intro to Circuits Kit, the Battery Block
didn’t have enough voltage for this. If
two LEDs work now, estimate the forward
voltage of one LED.

Try looking up an LED datasheet (we’ll Figure 5
post ours on our website too), and find the
forward voltage value. It shows exactly how
much voltage one LED needs to light up.

 WHY IT MATTERS

 The USB-C Power Block gives you a clean, compact way to power your
 builds on a desk or in a classroom, without recharging a battery. It’s
 great for testing circuits or running continuous demonstrations.
 Use the Battery Block when you need portability, and the USB-C Block
 when you want steady, plug-in power.

 4

## PDF page 5

Battery Block vs. USB-C Power Block

 Feature Battery Block USB-C Power Block

 Size 4 × 8 stud block 2 × 4 stud block

 Built-in rechargeable LiPo External USB-C cable and
 Power Source
 battery charger

 USB-C
 Port Type USB-C (for power input )
 (for charging only)

 Portability Fully portable Must stay plugged in

 3.7 V (drops to 3.0 V
 Voltage 5V
 as discharged)

 Mobile builds, classroom Desk projects, testing, or
 Best For
 activities, or playtime use display builds

 Can power multiple blocks May dim with high-current parts
 Notes
 at once like motors or multiple LEDs

Project 2: LEDs
You met LEDs in the Intro to Circuits Kit, and you already know they’re lights that only
work in one direction.

In this kit, we’ll dig deeper, learning why LEDs behave that way, how resistors protect
them, and how voltage affects brightness.

 Figure 6

 5

## PDF page 6

Try this: LEDs
Build a circuit using your USB-C Power Block, a wire
connector, an LED, and one of your resistors. For
visibility, orient the two-way LED so it lights blue.
Start with the 100 kΩ resistor, then work your way
down to 47 kΩ, 10 kΩ, and 1 kΩ.
Watch how the LED’s brightness changes each time. Figure 7
Try swapping between the white, blue, and red LEDs:
do they all shine with the same intensity? We’ll discuss
Resistors a bit later in this Learning Guide.

What’s Going On
Every LED has a forward voltage-the voltage where it begins conducting
strongly and producing light.
For example, a red LED glows nicely around 2 V. Give it a little more, and the current (the
flow of electricity) rises a lot faster than you’d expect; that’s called an exponential curve.
At 2.0 V → the LED is happy At 2.2 V → it’s very bright
At 2.1 V → it’s bright At 2.3 V → it might exceed the safe range!

That’s why every LED needs some way to limit their current. In most simple circuits, we
use a resistor.

Why the Resistor Helps
Think of a resistor as a speed bump (or
even a safety valve) for electrons. It slows
the current so the LED stays safe and
glows steadily, even if your battery voltage
changes. The higher the resistance value,
the dimmer (and safer) the light.

Water Analogy
Imagine water flowing through pipes:

 The LED is a small water wheel that
 likes a gentle flow.

 The resistor is a narrow pipe that limits the flow.

 Too much flow and the wheel spins out of control; the resistor keeps the flow
 just right.

 6

## PDF page 7

NOTE

 Throughout this guide, we often use water as an analogy for electricity.
 It’s a helpful way to picture what’s happening in a circuit: we can see how
 water moves, but not how electricity flows. While the comparison isn’t
 perfect, it can make many ideas easier to understand. Think of wires as
 pipes, resistors as narrow sections that slow the flow, and LEDs or motors
 as devices that use the energy from that flow to do work.

Quick Tip
When experimenting, always start with a higher-value resistor first.
It’s safer for your LED circuit. Then work your way to smaller values
until you reach the brightness you want.

Next you will use resistors to control brightness even more precisely.

Project 3: Resistors
A resistor is an electronic component that resists or limits the flow of electric current in
a circuit. You can think of it like a narrow section of a water pipe; it slows down the flow
(current) and drops some of the pressure (voltage).

How Resistors Work
Electricity flows because of a voltage difference between two points. The resistor’s
material, typically a mix of carbon or metal oxide, makes it harder for electrons to flow.
This opposition to current is called resistance, measured in ohms (Ω).
More ohms means more resistance and less current flow.

Resistors are used to:
 Control current:
 Prevents too much current from damaging other components
 (like in SparkBlocks LEDs).

 Divide voltage:
 Can split a voltage into smaller portions when used in pairs
 (called a voltage divider).

 Convert energy:
 Converts some of the electrical energy into heat.

 7

## PDF page 8

Try this: Resistors
Using the same circuit from the LED experiment,
replace the wire with another resistor of any value.
Now you have two resistors in series: the current
must pass through both, so the total resistance of
the circuit increases. Did the LED get brighter or
dimmer?
Next, try stacking one resistor on top of the other
instead of end to end. This connects them in Figure 8
parallel, giving the electricity two paths to travel.
Do you notice the LED shining brighter again?
In series, resistors add up and limit current more. In
parallel, they share the flow and reduce the overall
resistance.
Engineers use these two combinations to control
exactly how much current moves through different
parts of a circuit.
 Figure 9
Types of Resistors
 Fixed resistor:
 one constant resistance value (most common). We have four values for
 you in this kit. 100,000 ohm (100 KΩ), 47,000 ohm (47 KΩ), 10,000 ohm
 (10 KΩ), and 1,000 ohm (1 KΩ).

 Variable resistor:
 Sometimes called a potentiometer. With these, we can adjust the
 resistance manually (used for dimmers or volume controls). The
 potentiometer in the circuit kit is a variable resistor.

 Thermistor:
 changes resistance with temperature.

 Photoresistor:
 changes resistance with light intensity. These are also known as a light-
 dependent resistors (LDR), or photoconductive cells.

 FUN FACT

 Even your skin is a resistor. Dry skin can measure between 40,000
 and one million ohms, while wet skin drops to as low as a few thousand
 ohms. You can even use your finger to control a transistor by letting
 a tiny current flow through your skin - you’ll learn how to do that in the
 Transistors section later in this Learning Guide.

 8

## PDF page 9

Now add timing and energy storage with capacitors.

Project 4: Capacitors
A capacitor is like a tiny rechargeable bucket for electricity. It doesn’t
store a lot of energy, but it can fill up and empty very quickly.
You’ll find capacitors in almost every electronic device; they smooth out
power, create timing delays, and even make sounds possible in circuits
with speakers.

How it works:
 When electricity flows into the capacitor, it charges up by storing energy
 between two plates separated by an insulator.

 When the power source is removed, the capacitor can discharge, releasing that
 stored energy back into the circuit.

It fills and empties many times per second, far faster than you can blink, which makes it
perfect for creating bursts of power or filtering out voltage ripples.

Understanding Capacitance
The amount of electricity that a capacitor can store is called capacitance, measured
in farads (F). One farad is actually a huge amount of capacitance, so most capacitors
are measured in smaller units.

 Symbol Name Fractions of a Farad Example

 mF millifarad 1/1000 0.001 F

 μF microfarad 1/1,000,000 0.000001 F

 nF nanofarad 1/1,000,000,000 0.000000001 F

 pF picofarad 1/1,000,000,000,000 0.000000000001 F

In our kit you’ll find capacitors of 100 nF, 1 μF, 10 μF and 100 μF.

Smaller ones like 100 nF and 1 μF react quickly, perfect for filtering noise or smoothing
power. Larger ones like 10 μF and 100 μF store more energy and can create short delays or
power bursts.

 9

## PDF page 10

Try this: Capacitors
Step 1
Place your Battery Block on a build plate and an
LED Block two studs away. Connect them with a
slide switch on the positive (+) side and a 1×4 wire
on the negative (–) side.
Then, two studs away from the LED, place a 1×4
capacitor (100 μF). Capacitors in this kit are non-
polarized, so orientation does not matter. If your
capacitor has a ‘+’ mark, match polarity.
 Figure 10
Step 2
Add a 1×2 wire on top of the 1×4 wire; this adds
vertical spacing.
Place two 1×2 wires on top of the first capacitor,
then add another 1×3 capacitor (100 µF) on top to
create a capacitor bank.
Using two capacitors together increases total
capacitance, allowing more stored energy and a
brighter flash. Figure 11

Step 3
Add a 1×4 wire connecting the slide switch to the
capacitor bank on the “positive” side of the circuit.
On the other side of the capacitor bank, connect a
push button switch leading back to the negative
(black) wire path.

 Figure 12
Now let’s fire up the circuit!
 Charge the capacitors: slide the switch on so the LED lights up, then press and
 1 hold the pushbutton for a few seconds to charge.

 2 Turn off the switch: slide it off; the LED will go dark.

 Release the stored energy: when you’re ready and watching carefully, press
 3 the push button again and notice the LED flash as the capacitors discharge their
 stored power.

You’ve just built a simple capacitor charging and discharging circuit; the same
principle used in camera flashes and power-smoothing circuits.

10

## PDF page 11

WHY IT MATTERS

 Capacitors smooth audio, stabilize voltage in phones and computers,
 and power camera flashes. In your builds, they let you explore timing,
 power bursts, and charging effects, which are core ideas in real
 electronics.

 To automate circuits, you will use transistors as controlled switches.

Project 5: Transistors
A transistor is like a tiny electric switch. It can turn current on and off, but instead of
your finger pressing a button, it uses a tiny electric signal to do it!

Transistors are super-useful because they can:

 Turn things on and off automatically

 Use weak signals to control stronger electrical flows

 Allow modern computers to run, by switching billions of
 times every second!

Transistors are one of the most important inventions in history.
Billions of them fit inside every computer chip.

How They Work
A transistor has three parts:

 Base: the tiny control input

 B

 Collector: where current enters C E Emitter: where current flows out

When a small current enters the base, it lets a much larger current flow from the
collector to the emitter. It is like using a tiny tap to control a big water valve.

Your SparkBlocks transistor blocks have four conductive pins. The X pin isn’t part of the
transistor itself; it simply extends the connected stud up and down, acting as a pass-
through. This can be handy in certain circuit layouts, like the one in the next experiment.

 11

## PDF page 12

WHY IT MATTERS

 Transistors are the heart of all modern electronics. They are found
 in amplifiers, computers, sensors, and anything that responds
 automatically to signals. Learning how they work sets you up to
 understand the logic behind circuits, coding, and robotics.

Try this: Transistors
Build a simple test circuit using your Battery Block and an NPN Transistor Block.

Connect the Collector of the transistor to
the positive (+) side of the battery, and the
“X” to the negative (–) side. Then place
a 2 × 1 LED Block on top so it bridges the
Emitter and “X” studs; this completes the
output path of the circuit.

Now touch your finger across the two
free studs on the transistor (the Base
and Collector). You’ll see the LED glow
faintly! Now try again after lightly wetting
your finger: the LED glows brighter! Your Figure 13
skin acts like a resistor that controls how
much current flows into the Base of the
transistor.

Dry skin has high resistance, so only a small current flows and the LED stays dim. Wet
skin has lower resistance, allowing more current to reach the Base and fully turn on the
transistor, making the LED shine brighter. To see a more advanced circuit that uses a
transistor automatically, try building the Castle Night Light included with this kit.

The IR Remote Switch uses the same transistor idea with a light-based signal.

 There are two main types of transistors in your kit: NPN and
 PNP. They both work like switches, but in opposite ways. An
 NPN turns on when its Base is driven higher than its Emitter,
 while a PNP turns on when its base is driven lower than its
 Emitter.

12

## PDF page 13

Project 6: IR Remote Control
Think of the IR Remote Switch Block as a transistor that listens
for invisible light. When it “sees” a signal from your remote,
it turns power on or off in the same way a transistor switches
current inside a circuit.

When your remote sends out a flash of infrared light, the block
detects it and switches your circuit on or off.

How It Works
Every time you press a button on the remote, it sends a special, short burst of infrared
light. The IR receiver in your block can “see” that burst even though your eyes cannot.
When the block receives the signal, it toggles its built-in transistor:

 • If the circuit was off, it turns on.
 • If the circuit was on, it turns off.

In our case, it does not matter which button you press. The block only reacts to the
first short “wake-up” flash that every remote sends before its code. (In more complex
circuits, each button has a unique code burst, so the receiver can take different
actions.)

 Figure 14

Try this: IR Remote Control
Connect your IR Remote Switch Block between the Battery Block and an LED. One
side of the IR Remote Switch Block takes in Power and Ground. The other side always
outputs Ground, and outputs Power only when switched on.

Press any button on the remote to turn the LED on. Press again to turn it off. By the way,
this is achieved using a transistor!

You can add this block to almost any circuit you built earlier to make it wireless.

 13

## PDF page 14

Understanding Remote Controls
A TV remote sends commands using invisible infrared light, a bit like
Morse code made of flashes.

When you press a button:

 1 The remote’s microchip looks up a code for that button.

 It turns the IR LED on and off very quickly (around 38 kHz) to send that code as a
 2 pattern.

 The receiver (in your block or TV) detects those pulses (filtering out other
 3 wavelengths) and decodes them back into a digital command.

Each brand uses a slightly different “language,” called a protocol, so your LG remote
doesn’t accidentally control your Samsung TV. These protocols define how the “on” and
“off” pulses are timed, how long the start bit lasts, and how many bits make up a code.

Common protocols:

 Typical Sample IR
 Protocol Used by Notes
 Bits Code (Hex)
 Samsung, LG, Very common in
 NEC 32 bits E0E040BF
 Hisense modern TVs

 Philips, some Older, simple toggle
 RC5 14 bits 0×10 0×10
 Panasonic system

 12, 15, or 20 Used in many Sony
 Sony SIRC Sony A90
 bits products

 More complex;
 Panasonic Panasonic 48 bits 400401 includes device +
 function IDs

Example: NEC Protocol (used by Samsung, LG)
Samsung Power Button uses NEC protocol and sends the code E0E040BF.

It contains an address (E0E0) and a command (40 for Power) with a built-in check to
prevent errors (BF). These codes might look small, but each one represents a long
series of timed flashes that the TV translates back into a number.

You don’t need to decode these for your block; it only watches for the short wake-up
flash that starts every message.

14

## PDF page 15

What’s Inside
Inside the block is a transistor acting as a digital switch. The infrared signal from the
remote triggers a small current at the transistor’s base, which controls a larger current
through the rest of the circuit. This is the same principle that makes all kinds of remote
controls work, from TVs to drones.

 FUN FACT

 If you point a TV remote at your phone’s camera and press a button,
 you’ll see the IR LED blink white or purple on your screen, because most
 phone cameras can see infrared light, even though your eyes can’t!

What Is Light?
Light is energy that travels in waves, like ripples in water. The length of the distance
between some wave peaks is known as the wavelength. Some of these wavelengths
are short, some are long. The kind of light we see (like red, blue, and yellow) is only a
tiny part of a much bigger thing called the electromagnetic spectrum.
The Electromagnetic Spectrum (All the “Light” There Is)
Here’s how it goes, from the longest waves (low energy) to the shortest waves (high energy):

 Can You
 Type of Wave What It Does Wavelength Size
 See It?
 Bring music to your car
 Big, like buildings or
 Radio Waves radio or Wi-Fi to No
 football fields
 your tablet
 Heat food and send phone About the size of your
 Microwaves No
 signals hand

 From about the width
 Feels like warmth; used in of a pinhead down No, but you
 Infrared Light
 remotes and heaters to smaller than a can feel it
 bacterium

 The colors you can see
 About 100 times
 (red, orange, yellow,
 Visible Light smaller than the Yes!
 green, blue,
 width of a human hair
 indigo, violet)
 Comes from the Sun; gives No, but your
 Ultraviolet (UV) Even smaller
 you a tan or sunburn skin feels it
 Let doctors see
 X-Rays Super tiny No
 inside your body
 Made by stars and The tiniest, most
 Gamma Rays No
 explosions in space powerful
 15

## PDF page 16

The Part We Can See
The middle part, Visible light, is the rainbow your eyes can detect:
Red → Orange → Yellow → Green → Blue → Indigo → Violet
(That’s where the name “ROY-G-BIV” comes from!)
Everything below red (longer waves) is infrared, and everything above violet (shorter
waves) is ultraviolet.

Project 7: Wires
Dupont wires are the little colorful jumper wires with metal ends that you can plug
in and out of holes or pins. They’re like tiny electric extension cords that help you
connect parts that aren’t right next to each other.

Why Wires Matter
Sometimes your blocks are too far apart to touch. Wires let you connect power and
signals across a gap so your circuit still works.

They also make it easy to build off-grid or custom layouts instead of staying on one flat
surface.

Try this: Wires
Use a Battery Block, N20 gearbox motor, and
Dupont wires. Your Dupont wires come joined
together in a ribbon cable. Gently peel them apart
with your fingers to use single wires, or keep a few
connected if that works better for your circuit.

Connect the N20 gearbox motor to the battery
 Figure 15
using the wires instead of placing the blocks
directly together.

You have extended your circuit using conductors
instead of relying only on brick-to-brick contact.

Now try this again using the stud-to-wire
connectors: this allows you to bring a switch into
the circuit, and can work with many different
 Figure 16
components that don’t have wire entry points.

16

## PDF page 17

How It Helps You Build
Dupont wires are designed not only to work in
SparkBlocks, but also to interface perfectly with
breadboards.

A breadboard is a reusable testing platform that lets
you connect LEDs, resistors, sensors, and other parts
without soldering. By practicing with Dupont wires
now, you’re already learning the same prototyping
skills engineers use to design and test real circuits
before building them on printed circuit boards
(PCBs).

Because these wires can plug in and out easily,
you can quickly test new circuit ideas. If a design Figure 17
does not work, just move the wires and try again; no
soldering, no glue, no problem. As you experiment,
you’ll learn how real engineers test new circuits
before locking them into a final design.

How Engineers Use Breadboards
 Prototyping circuits –
 try out new designs quickly and safely.

 Testing and debugging –
 measure voltage or current to see what works.

 Teaching and demonstrations –
 build examples in seconds without tools.

Interfacing with other modules – connect microcontrollers, sensors, or SparkBlocks
with jumper wires.

Your Dupont wires fit perfectly into breadboards, so when you are ready to explore
more advanced projects, you will already know how to use them.

 FUN FACT

 The name “breadboard” comes from the early days of electronics, when
 hobbyists built early circuits on actual wooden bread cutting boards.

 17

## PDF page 18

Project 8: CrossOver
When you build with conductive blocks, current normally flows
in straight lines, which can make your layout large or awkward.
The CrossOver Block helps you reroute electricity in your circuit.
Additionally, the CrossOver lets you change direction or connect lines
that need to pass over each other in a tidy way.

How It Works
Inside the CrossOver, current from one corner connects diagonally to the opposite
corner. This allows current to “cross over” without touching other paths. You can use it
to reverse polarity, simplify wiring, or create more compact builds.

Try this: CrossOver
Connect your CrossOver Block between the Battery Block and a 2-direction LED.

Notice how the LED is a different color when you use the CrossOver compared with
when it is connected in the same orientation to the Battery Block.

The CrossOver has swapped which side of the circuit receives positive and negative
power, so the current now flows the opposite way.

 Figure 18

 WHY IT MATTERS

 The CrossOver Block is a small part that unlocks big flexibility. Without
 it, circuits that require polarity changes or compact routing would
 take many extra wire connections. With it, you can build cleaner, more
 efficient circuits that fit neatly into your models.

18

## PDF page 19

Project 9: N20 Motor
The N20 Motor Block is similar to the R300 Motor Block from your Intro
to Circuits Kit, but it’s designed for stronger torque and easier building.

What’s Different
The motor shaft is positioned at a 90-degree angle compared to the R300, which
makes it perfect for use as a wheel or gear drive.

It has built-in gears that reduce its speed and increase its torque (twisting force).
Higher torque is what lets your motor move heavier parts, albeit at lower speeds.

This combination of slower speed and higher torque gives you better control for
vehicles, machines, and moving models.

Try this: N20 Motor
Connect your N20 Motor Block to the USB-C Power Block using the Crossover; it’s a
tidy way to connect a 2 stud wide device to conductors that are 4 studs apart!

Now move the motor to the other end of the crossover brick, without rotating it
around: Notice how the direction of spin changes. That is because the CrossOver flips
the polarity diagonally.

 Figure 19

 Figure 20

 19

## PDF page 20

WHY IT MATTERS

 The N20 motor will help you explore how real machines balance speed
 and force.

 • A small gear meshing with a big gear wheel makes the wheel turn
 slowly but with more strength.
 • A big gear on a small gear with a wheel makes it spin faster but with
 less power.

 You will see the same ideas used in cars, electric tools, and robots.
 Later, when you combine the N20 motor with gears or sensors, you will
 be building the foundation for robotics and automation.

What’s Next
You’ve now explored all the key parts of your Expansion Kit: USB-C power block,
resistors, capacitors, transistors, the IR Remote Switch, wires, the CrossOver, and the
N20 motor.

With these tools, you can combine what you learned in the Intro to Circuits Kit to create
circuits that use light, sound, and motion in new ways.

Start by trying the Expansion Kit builds that came with this set:
 Night Light:
 transistor plus photoresistor control

 Bricks Clean-Up Bot:
 motorized pusher for cleaning up small bricks

 Parade Float:
 add color, motion, and sparkle to your creations

 Dual Conveyor Belt System:
 move your parts to the build site!

 CLEANUP BOT

20

## PDF page 21

Safety and Power Supply Notes
z Use only a standard USB power supply or charger (like those used
 for phones, tablets, or laptops; Safety Extra-Low Voltage [SELV]).
z Do not use damaged or modified power supplies.
z The power supply is not a toy and should be handled by an adult.
z Unplug the USB cable before cleaning or when the toy is not in use.
z Recommended rating: 5 V DC, 1 A.

 WARNING: This product contains a Button or Coin Cell
Battery. A swallowed Button or Coin Cell Battery can cause
internal chemical burns in as little as two hours and lead to death.
Dispose of used batteries immediately. Keep new and used
batteries away from children. If you think batteries might have
been swallowed or placed inside any part of the body, seek
immediate medical attention.

 NIGHT LIGHT

 CONVEYOR BELT

 PARADE FLOAT

 21

## PDF page 22

Once you’ve completed those,
visit SparkBlocks.ca for more Theme Builds:
 Patrol Car:
 simple wheel drive, light and sound.

 Fire Truck:
 gearbox motion, independent light and sound control

 6-Legged Walking Ant:
 gears and movement

 Mighty Machines 3-in-1 Kit:
 A slow-moving windmill, a candy dispenser, and an awesome marble lifter!

Each project expands on what you’ve learned and shows new ways to bring your brick
creations to life.

22

## PDF page 23

Parts List

Part Number Part Qty Image

 BC1121 USB-C Power Block, 2×4 1

 BC1004 Motor, High Torque, N20 2

 BC1009 Light, 1×2, White 2

 BC1010 Light, 1×3, Blue 2

 BC1015 Remote Block 1

 BC1016 Remote Control 1

 BC1091,
 Resistor, 1×4: 1K, 10K, 47K, 100K ohm 4
 BC1092,

 BC1093,

 BC1094

 BC1140,
 Resistor, 1×3: 1K, 10K, 47K, 100K ohm 4
 BC1143,

 BC1146,

 BC1149

 BC1095,
 Capacitor, 1×4: 100nF, 1uF, 10uF, 100uF 4
 BC1096,

 BC1097,

 BC1098

 BC1152,
 Capacitor, 1×3: 100nF, 1uF, 10uF, 100uF 4
 BC1155,

 BC1158

 BC1161

 23

## PDF page 24

Parts List, Continued

 Part Number Part Qty Image

 BC1099 Transistor, 2×4, NPN 2

 BC1100 Transistor, 2×4, PNP 2

 BC1026 Cross Over Connector 1

 BC1025 Stud To Wire 1×2 4

 BC1122 Dupont Jumper Wire Set 1

 BC1013 Slide Switch 1

 BC1014 Push Button 1

 BC1018 Photoresistor 1

 BC1019 Wire, 1×4, Red 2

 BC1020 Wire, 1×4, Black 2

 BC1021 Wire, 1×3, Red 2

 BC1022 Wire, 1×3, Black 2

 BC1023 Wire, 1×2, Red 2

 BC1024 Wire, 1×2, Black 2

 BC1123 USB-C Cable, 600cm 1

 BC1124 Building Bricks, Expansion Kit 1

24
