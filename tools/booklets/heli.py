"""The rescue helicopter as data. Units: x,y in studs (8 mm), z in plates (3.2 mm).
x: 0 = NOSE .. 20 = TAIL.  y: 0 = pilot's LEFT (battery plus) .. 4 = pilot's RIGHT (battery minus).
The battery's USB hole points at the TAIL, so its 2 gold studs are near the nose, at (3,0) + and (3,3) -.

Two separate circuits, side by side. Everything on the LEFT is +, everything on the RIGHT is -:
  lights:  battery + > light switch (forward) > landing light and rainbow light > battery -
  engine:  battery + > engine switch (backward) > R300 main rotor motor, and N20 tail motor through 2 jumper wires > battery -
"""
from car import part, S, P, YEL, RED, BLK, GRN, LG, ORG, BLU, CLR, WOR
DG="#1F7A3A"; GRY="#9BA09E"; FAN="#6F7276"
STOCK = {   # both kits together
 "Yellow beam 1x12":4, "Red brick 1x2 with hole":16, "Yellow plate 2x6":4, "Battery block":1, "White light 1x4":1, "Rainbow light 1x4":1,
 "Red brick 2x4":6, "Slide switch":2, "Black wire 1x4":4, "Red wire 1x4":4, "Blue beam 1x16":4, "Stud-to-wire block":4, "Big motor":1,
 "N20 motor":2, "Yellow curved slope 1x6":4, "Jumper wire":4, "Orange wheel":12, "Blue slope 1x3":3, "Clear panel 1x2":12,
 "Yellow round brick 2x2":2, "Blue axle pin":4, "Gray connector":1, "Fan blade":1,
}
HOLE="Red brick 1x2 with hole"
def wire(col,x,y,z,step): return part("wire",f"{col} wire 1x4",x,y,z,4,1,3,RED if col=="Red" else BLK,step)
def hole(x,y,z,step): return part("brickh",HOLE,x,y,z,2,1,3,RED,step)
SHAFT=(8*S+1.6, 2*S)                       # main rotor shaft in mm: the round part sits a little away from the gold studs
Z_MOTOR=12*P                               # top of the big motor's square part, in mm

PARTS = [
 # skids
 part("beam","Yellow beam 1x12",1,-1,-7,12,1,3,YEL,1), part("beam","Yellow beam 1x12",1,4,-7,12,1,3,YEL,1),
 *[hole(x,y,-4,1) for y in (-1,4) for x in (3,9)],
 part("plate","Yellow plate 2x6",3,-1,-1,2,6,1,YEL,2), part("plate","Yellow plate 2x6",9,-1,-1,2,6,1,YEL,2),
 part("batteryb","Battery block",3,0,0,8,4,3,YEL,3),
 # nose, built on the table first
 part("ledy","White light 1x4",0,0,0,1,4,3,CLR,4,plus=(0,0),minus=(0,3)),
 part("brick","Red brick 2x4",1,0,0,2,4,3,RED,4),
 part("brick","Red brick 2x4",0,1,3,4,2,3,RED,5),
 part("switch","Slide switch",0,0,3,4,1,3,BLK,5,sid="lights"),
 wire("Black",0,3,3,5),
 # boom and lane 1
 part("beam","Blue beam 1x16",4,1,3,16,1,3,BLU,7), part("beam","Blue beam 1x16",4,2,3,16,1,3,BLU,7),
 hole(4,0,3,8), hole(4,3,3,8), wire("Red",6,0,3,8), wire("Black",6,3,3,8),
 part("rainbow","Rainbow light 1x4",0,0,6,1,4,3,CLR,9,plus=(0,0),minus=(0,3)),
 # engine
 part("switch","Slide switch",3,0,6,4,1,3,BLK,11,sid="engine"), wire("Black",3,3,6,11),
 part("brick","Red brick 2x4",6,1,6,4,2,3,RED,12), hole(7,0,6,12), hole(7,3,6,12),
 part("stw","Stud-to-wire block",9,0,6,2,1,3,DG,12,gold=(9,0),hole="+x"), part("stw","Stud-to-wire block",9,3,6,2,1,3,DG,12,gold=(9,3),hole="+x"),
 part("r300","Big motor",6,0,9,4,4,3,ORG,13),
 # tail
 part("motor","N20 motor",16,0,6,2,4,6,ORG,15,flip=True,mid="L"),
 part("curve","Yellow curved slope 1x6",10,1,6,6,1,3,YEL,15), part("curve","Yellow curved slope 1x6",10,2,6,6,1,3,YEL,15),
 *[hole(18,y,z,16) for z in (6,9) for y in (1,2)],
 part("slope1","Blue slope 1x3",17,1,12,3,1,3,BLU,16), part("slope1","Blue slope 1x3",17,2,12,3,1,3,BLU,16),
 part("cable","Jumper wire",0,0,0,0,0,0,RED,17,a=(11*S,.5*S,7.5*P),b=(16*S,2*S-2.3,6*P+9.6+5.8),up=9),
 part("cable","Jumper wire",0,0,0,0,0,0,BLK,17,a=(11*S,3.5*S,7.5*P),b=(16*S,2*S+2.3,6*P+9.6+5.8),up=9),
 part("wheel","Orange wheel",17,-1,9,0,1,0,WOR,18,side=-1,zc=6*P+9.6),
 # crew
 part("panel","Clear panel 1x2",1,1,6,1,2,6,CLR,20), part("round","Yellow round brick 2x2",2,1,6,2,2,3,YEL,20), part("round","Yellow round brick 2x2",4,1,6,2,2,3,YEL,20),
 # main rotor, built in the hand first
 part("pin","Blue axle pin",0,0,0,0,0,0,"#1558C8",21,at=SHAFT,z0=Z_MOTOR+8.5+16),
 part("coupler","Gray connector",0,0,0,0,0,0,GRY,21,at=SHAFT,z0=Z_MOTOR+8.5),
 part("fan","Fan blade",0,0,0,0,0,0,FAN,21,at=SHAFT,z0=Z_MOTOR+8.5+16),
]
LAST=23                                    # steps 6, 10, 14, 19, 22 and 23 join parts or test them, and add none
NOSE=(4,5)                                 # steps built on the table
