"""The police car as data. Units: x,y in studs (8 mm), z in plates (3.2 mm).
x: 0 = FRONT (USB end) .. 16 = BACK.  y: 0 = driver's LEFT (battery minus) .. 4 = driver's RIGHT (battery plus).

Two separate circuits:
  headlights: battery + > light switch > lights > transistor > battery -, steered by the photo sensor and a 47K resistor
  chase mode: battery > remote block > roof light, siren + speaker, and engine switch > motor

Motor direction comes from the Parade Float: the car drives forward when the motor's BACK gold stud is + and its FRONT one is -.
"""
from car import part, YEL, RED, BLK, GRN, LG, ORG, BLU, CLR, WOR
DRED="#8E2A28"; LIME="#C3E01F"; PUR="#6E2C9C"; SPK="#1F5FCF"

STOCK = {   # both kits together
 "Gray baseplate 6x12":1, "Blue beam 1x16":4, "Red brick 1x2 with hole":16, "Battery block":1, "N20 motor":2,
 "Yellow half bushing":16, "Black axle, 6 long":3, "Orange wheel":12, "Yellow rubber band":8, "Green brick 1x4 with holes":16,
 "Red brick 2x4":6, "Red beam 1x6":2, "NPN transistor":2, "47K resistor 1x3":1, "Photo sensor":2, "White light 1x2":2,
 "Rainbow light 1x4":1, "Siren block":1, "Speaker block":1, "Remote block":1, "Slide switch":2,
 "Red wire 1x4":4, "Red wire 1x3":3, "Red wire 1x2":3, "Black wire 1x4":4, "Black wire 1x3":3, "Black wire 1x2":3,
 "Blue plate 1x4":8, "Clear panel 1x2":12, "Yellow round brick 2x2":2, "Stud-to-wire block":4,
}
HOLE="Red brick 1x2 with hole"
def wire(col, x, y, z, dx, dy, step):
    n=max(dx,dy); return part("wire",f"{col} wire 1x{n}",x,y,z,dx,dy,3,RED if col=="Red" else BLK,step)

PARTS = [
 part("plate","Gray baseplate 6x12",2,-1,-1,12,6,1,LG,1,bench=True),
 part("beam","Blue beam 1x16",0,0,0,16,1,3,BLU,1),
 part("beam","Blue beam 1x16",0,3,0,16,1,3,BLU,1),
 part("brickh",HOLE,3,1,0,1,2,3,RED,2),
 part("brickh",HOLE,9,1,0,1,2,3,RED,2),
 part("brickh",HOLE,15,1,0,1,2,3,RED,2),
 part("battery","Battery block",0,0,3,8,4,3,YEL,3),
 part("bush","Yellow half bushing",9,4,6,0,0,0,YEL,4),
 part("motor","N20 motor",8,0,3,2,4,6,ORG,4),                      # rod on the RIGHT, gold studs on the LEFT: front (8,0) meets the remote block's -, back (9,0) the engine switch
 part("brick","Red brick 2x4",10,0,3,2,4,3,RED,5),
 part("brick","Red brick 2x4",12,0,3,2,4,3,RED,5),
 part("brick","Red brick 2x4",14,0,3,2,4,3,RED,5),
 part("beam","Red beam 1x6",10,0,6,6,1,3,RED,6),
 part("beam","Red beam 1x6",10,3,6,6,1,3,RED,6),
 *[part("axle","Black axle, 6 long",x,-1,1.8,0,6,0,BLK,7) for x in (1,7,13)],
 *[part("wheel","Orange wheel",x,-1,1.8,0,1,0,WOR,8,side=-1) for x in (1,7,13)],
 *[part("wheel","Orange wheel",x,4,1.8,0,1,0,WOR,8,side=1) for x in (1,7,13)],
 # layer 1 (z 6..9), on the battery
 part("brickh","Green brick 1x4 with holes",0,0,6,1,4,3,GRN,9),
 part("npn","NPN transistor",1,0,6,2,4,3,LIME,9),                   # E (2,0)  B (2,3)  X (1,0)  C (1,3)
 part("brickh","Green brick 1x4 with holes",3,0,6,1,4,3,GRN,10),
 wire("Black",4,0,6,4,1,10),
 part("brick","Red brick 2x4",4,1,6,4,2,3,RED,10),
 part("switch","Slide switch",4,3,6,4,1,3,BLK,10,sid="lights"),
 # layer 2 (z 9..12)
 wire("Black",2,0,9,3,1,11),
 part("resistor","47K resistor 1x3",2,3,9,3,1,3,DRED,11,ohm="47K"),
 part("brickh",HOLE,2,1,9,1,2,3,RED,11),
 part("led","White light 1x2",0,0,9,2,1,3,CLR,12,plus=(0,0),minus=(1,0)),
 part("led","White light 1x2",0,3,9,2,1,3,CLR,12,plus=(0,3),minus=(1,3)),
 part("brickh",HOLE,0,1,9,1,2,3,RED,12),
 part("brickh",HOLE,1,1,9,1,2,3,RED,12),
 # layer 3 (z 12..15)
 wire("Red",0,0,12,1,4,13),
 wire("Black",1,0,12,1,4,13),
 part("ldr","Photo sensor",2,0,12,1,4,3,DRED,14),
 wire("Red",3,3,12,2,1,14),
 wire("Red",0,3,15,4,1,15),
 # middle and engine
 part("brick","Red brick 2x4",3,1,9,4,2,3,RED,17),
 part("brickh",HOLE,5,0,9,2,1,3,RED,17),
 part("remote","Remote block",7,0,9,2,4,3,BLK,17),
 part("switch","Slide switch",9,0,9,1,4,3,BLK,18,sid="engine"),
 # siren and speaker in the trunk
 part("siren","Siren block",10,0,9,2,4,3,PUR,19),                   # + (10,3)  - (10,0)  out (11,0) (11,3)
 part("speaker","Speaker block",12,0,9,4,4,3,SPK,19),               # gold studs (12,0) (12,3)
 wire("Black",11,3,12,2,1,20),
 wire("Black",11,0,12,2,1,20),
 part("stw","Stud-to-wire block",7,3,12,2,1,3,"#1F7A3A",21,gold=(8,3),hole="-x"),   # only a riser: lifts the remote's + output to the next layer
 wire("Red",9,3,12,2,1,21),                                         # engine switch and siren +
 wire("Black",8,0,12,3,1,21),                                       # passes over the engine switch without touching it
 wire("Black",8,0,15,3,1,22),
 wire("Red",8,3,15,2,1,22),
 part("rainbow","Rainbow light 1x4",8,0,18,1,4,3,CLR,22,plus=(8,3),minus=(8,0)),   # above the remote's eye, clear of the engine switch
 # looks
 part("brickh",HOLE,3,1,12,1,2,3,RED,25),
 part("brickh",HOLE,3,0,12,2,1,3,RED,25),
 part("brickh",HOLE,3,1,15,1,2,3,RED,25),                           # wall: keeps the police light off the sensor
 part("plate","Blue plate 1x4",0,0,15,4,1,1,BLU,25),
 part("plate","Blue plate 1x4",0,0,16,4,1,1,BLU,25),
 part("plate","Blue plate 1x4",0,0,17,4,1,1,BLU,25),
 part("panel","Clear panel 1x2",4,1,12,1,2,6,CLR,25),
 part("round","Yellow round brick 2x2",5,0,12,2,2,3,YEL,25),
 part("band","Yellow rubber band",0,4,0,0,0,0,YEL,26),
]
LAST=26
