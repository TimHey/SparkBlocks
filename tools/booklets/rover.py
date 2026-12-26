"""Steerable rover. x,y studs, z plates. x=0 front, y=0 rover's LEFT, y=8 RIGHT. z=0 is the bottom of the motors.
Controller parts carry ctl=True and use the same directions: the driver sits at large x, looking toward x=0."""
from car import part, YEL, RED, BLK, GRN, DGRY, ORG, BLU, WOR
DG="#1F7A3A"
TOTAL={"N20 motor":2,"Black wire 1x2":3,"Stud-to-wire block":4,"Red brick 1x2 with hole":16,"Green brick 1x4 with holes":16,"Red brick 2x4":6,
 "Dark gray beam 1x10":2,"Red plate 2x8":8,"Blue plate 1x4":8,"Black axle, 6 long":3,"Orange wheel":12,"Thin black tire":2,"Blue slope 1x3":3,
 "Red slope 1x2":16,"Yellow round brick 2x2":2,"Gray brick 1x1":4,"Battery block":1,"Push button":2,"Jumper wire":4,"Red wire 1x4":4,"Red wire 1x3":3,"Red wire 1x2":3,"Red brick 1x6 with holes":2}
R_TIRE=15.0; R_WHEEL=12.0; SHAFT=9.6; HOLE=5.8          # mm
GROUND=SHAFT-R_TIRE
PARTS=[
 part("motor","N20 motor",1,0,0,2,4,6,ORG,1,flip=True,mid="L"),
 part("motor","N20 motor",1,4,0,2,4,6,ORG,1,mid="R"),
 part("wire","Black wire 1x2",1,3,6,1,2,3,BLK,2),
 part("stw","Stud-to-wire block",2,3,6,2,1,3,DG,2,gold=(2,3),hole="+x",wid="A"),
 *[part("brickh","Red brick 1x2 with hole",1,y,6,2,1,3,RED,2) for y in (0,1,6,7)],
 part("brickh","Green brick 1x4 with holes",7,2,0,4,1,3,GRN,3),
 part("brickh","Green brick 1x4 with holes",7,5,0,4,1,3,GRN,3),
 part("brick","Red brick 2x4",7,2,3,2,4,3,RED,3),
 part("brick","Red brick 2x4",9,2,3,2,4,3,RED,3),
 part("beam","Dark gray beam 1x10",1,2,6,10,1,3,DGRY,4),
 part("beam","Dark gray beam 1x10",1,5,6,10,1,3,DGRY,4),
 part("plate","Red plate 2x8",1,0,9,2,8,1,RED,5),
 part("plate","Blue plate 1x4",7,2,9,1,4,1,BLU,5),
 part("plate","Blue plate 1x4",10,2,9,1,4,1,BLU,5),
 part("axle","Black axle, 6 long",10,1,1.8,0,6,0,BLK,6),
 part("wheel","Orange wheel",10,1,1.8,0,1,0,WOR,6,side=-1),
 part("wheel","Orange wheel",10,6,1.8,0,1,0,WOR,6,side=1),
 part("wheel","Orange wheel",2,-1,3,0,1,0,WOR,7,side=-1,zc=SHAFT),
 part("wheel","Orange wheel",2,8,3,0,1,0,WOR,7,side=1,zc=SHAFT),
 part("tire","Thin black tire",2,-1,3,0,1,0,"#2B2D31",7,zc=SHAFT),
 part("tire","Thin black tire",2,8,3,0,1,0,"#2B2D31",7,zc=SHAFT),
 *[part("slope1","Blue slope 1x3",0,y,10,3,1,3,BLU,8) for y in (0,1)],
 *[part("slope1","Red slope 1x2",1,y,10,2,1,3,RED,8) for y in (6,7)],
 part("round","Yellow round brick 2x2",1,3,10,2,2,3,YEL,8),
 part("round","Yellow round brick 2x2",1,3,13,2,2,3,YEL,8),
 # controller (own coordinates; moved by CTL when both are shown together). The battery's gold studs are at its y=0 end.
 part("batteryr","Battery block",0,0,0,4,8,3,YEL,9,ctl=True),
 part("wire","Red wire 1x3",1,0,3,3,1,3,RED,9,ctl=True),
 part("wire","Red wire 1x3",1,7,3,3,1,3,RED,9,ctl=True),
 part("wire","Red wire 1x2",1,3,3,1,2,3,RED,9,ctl=True),
 part("brickh","Red brick 1x6 with holes",2,1,3,1,6,3,RED,10,ctl=True),
 part("brickh","Red brick 1x6 with holes",3,1,3,1,6,3,RED,10,ctl=True),
 part("wire","Red wire 1x4",1,0,6,1,4,3,RED,10,ctl=True),
 part("wire","Red wire 1x4",1,4,6,1,4,3,RED,10,ctl=True),
 part("button","Push button",3,0,6,1,4,3,BLK,11,ctl=True,bid="blue"),
 part("button","Push button",3,4,6,1,4,3,BLK,11,ctl=True,bid="red"),
 part("brickh","Red brick 1x2 with hole",2,3,6,1,2,3,RED,11,ctl=True),
 part("slopey","Blue slope 1x3",2,0,6,1,3,3,BLU,11,ctl=True,low=-1),
 part("slopey","Red slope 1x2",2,5,6,1,2,3,RED,11,ctl=True,low=1),
 part("stw","Stud-to-wire block",2,3,9,2,1,3,DG,12,ctl=True,gold=(3,3),hole="-x",wid="A"),
 part("stw","Stud-to-wire block",2,4,9,2,1,3,DG,12,ctl=True,gold=(3,4),hole="-x",wid="B"),
 part("stw","Stud-to-wire block",-1,0,3,2,1,3,DG,12,ctl=True,gold=(0,0),hole="-x",wid="C"),
]
CTL=(20,0,GROUND/3.2)
def moved(ps,o=CTL):
    import copy
    r=copy.deepcopy(ps)
    for p in r:
        if p.get("ctl"):
            p["x"]+=o[0]; p["y"]+=o[1]; p["z"]+=o[2]
            if "gold" in p: p["gold"]=(p["gold"][0]+o[0],p["gold"][1]+o[1])
    return r
# jumper wires: rover end, controller end, in mm (motor sockets: middle of the right motor's back face)
SOCK={"C":(24,45.4,15.4),"B":(24,49.6,15.4)}
def cables(o=CTL):
    ox,oy,oz=o[0]*8,o[1]*8,o[2]*3.2
    return [part("cable","Jumper wire",0,0,0,0,0,0,c,13,wid=w,a=a,b=(ox+b[0],oy+b[1],oz+b[2]),up=up) for w,c,a,b,up in (
      ("A","#2FA64A",(32,28,24),(16,28,33.6),34),("B","#D5262B",SOCK["B"],(16,36,33.6),30),("C","#2B2D31",SOCK["C"],(-8,4,14.4),16))]
