"""Writes builds/<name>/parts.csv from the build data, so the two always match.
usage: export_parts.py [car|quiz|traffic|rover|police|heli|tank ...]   (no names = all)"""
import collections, csv, importlib, os, sys
# booklet name -> part_id in inventory/
IDS={
 "Gray baseplate 6x12": "plate-6x12-gray",
 "Dark gray beam 1x10": "technic-brick-1x10-gray",
 "Red brick 1x2 with hole": "technic-brick-1x2-red",
 "Battery block": "battery",
 "N20 motor": "motor-n20",
 "Yellow half bushing": "half-bushing-yellow",
 "Black axle, 6 long": "axle-6-black",
 "Orange wheel": "pulley-wheel-orange",
 "Yellow rubber band": "belt-yellow",
 "Green brick 1x4 with holes": "technic-brick-1x4-green",
 "Crossover block": "crossover",
 "Red wire 1x2": "wire-1x2-red",
 "Black wire 1x2": "wire-1x2-black",
 "Red wire 1x3": "wire-1x3-red",
 "Black wire 1x3": "wire-1x3-black",
 "Red wire 1x4": "wire-1x4-red",
 "Black wire 1x4": "wire-1x4-black",
 "White light 1x2": "led-1x2",
 "Black slope 2x2": "slope-2x2-black",
 "Green tile 1x4": "tile-1x4-green",
 "Slide switch": "switch",
 "Red brick 2x4": "brick-2x4-red",
 "Remote block": "remote-block",
 "Remote control": "remote",
 "Clear panel 1x2": "panel-1x2x2-clear",
 "Yellow round brick 2x2": "round-brick-2x2-yellow",
 "Blue beam 1x16": "technic-brick-1x16-blue",
 "Green light 1x4": "led-green",
 "Red + blue light 1x4": "led-red-blue",
 "Push button": "button",
 "USB-C power block": "usb-power",
 "Black brick 1x3": "brick-1x3-black",
 "Red tile 2x4": "tile-2x4-red",
 "Stud-to-wire block": "stud-to-wire",
 "Red plate 2x8": "technic-plate-2x8-red",
 "Blue plate 1x4": "plate-1x4-blue",
 "Thin black tire": "thin-tire-black",
 "Blue slope 1x3": "slope-3x1-blue",
 "Red slope 1x2": "slope-2x1-red",
 "Gray brick 1x1": "brick-1x1-gray",
 "Red brick 1x6 with holes": "technic-brick-1x6-red",
 "Jumper wire": "jumper-wires",
 "Red beam 1x6": "technic-brick-1x6-red",
 "NPN transistor": "transistor-npn",
 "47K resistor 1x3": "resistor-1x3-47k",
 "Photo sensor": "photoresistor",
 "Rainbow light 1x4": "led-rainbow",
 "Siren block": "siren-ic",
 "Speaker block": "speaker",
 "Yellow beam 1x12": "technic-brick-1x12-yellow",
 "Yellow plate 2x6": "plate-2x6-yellow",
 "White light 1x4": "led-warm-white",
 "Big motor": "motor-r300",
 "Yellow curved slope 1x6": "curved-slope-1x6-yellow",
 "Blue axle pin": "axle-pin-blue",
 "Gray connector": "axle-connector-gray",
 "Fan blade": "fan-blade-gray",
 "Tan axle pin": "axle-pin-smooth-tan",
 "Blue plate 2x4": "technic-plate-2x4-blue"
}
FOLDER={"car":"spark-racer","quiz":"quiz-buzzers","traffic":"traffic-light","rover":"steerable-rover","police":"police-car","heli":"rescue-helicopter","tank":"steerable-tank"}
# things a build needs that are not in PARTS. jumper-wires counts sets, not single wires.
EXTRA={"car":{"Remote control":1,"Black wire 1x2":1},"rover":{"Gray brick 1x1":4,"Jumper wire":1},"police":{"Remote control":1},"tank":{"Remote control":1,"Jumper wire":1}}   # the car's extra black wire is for the motor fix, page 16
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","builds")
for m in sys.argv[1:] or FOLDER:
    n=collections.Counter(p["inv"] for p in importlib.import_module(m).PARTS if not p.get("again")); n.update(EXTRA.get(m,{}))
    if n["Jumper wire"]: n["Jumper wire"]=1   # one set, however many wires
    n=+n
    d=os.path.join(root,FOLDER[m]); os.makedirs(d,exist_ok=True)
    with open(os.path.join(d,"parts.csv"),"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(("part_id","qty")); w.writerows((IDS[k],v) for k,v in n.items())
    print(m,sum(n.values()),"parts")
