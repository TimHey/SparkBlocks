"""Steerable tank. x,y studs, z plates (a brick is 3). x=0 FRONT .. 13 BACK.  y=0 driver's LEFT .. 8 RIGHT.  z=0 is the bottom of the motors.

Level 1, remote (steps 1-18): two circuits that share the battery
  right track: battery + > long red wire > slide switch > right motor > battery -
  left track:  battery + > remote block > left motor > battery -
Level 2, two buttons on wires (steps 19-23): the remote block and the small red wire on it come off.
  left button > RIGHT motor, right button > LEFT motor, so each button steers the way it says.

Motor direction comes from the Parade Float: a motor rolls forward when its BACK gold stud is + and its FRONT one is -.
Extra keys: rot = drawn turned half way round. off = step where the part is taken off. again = a part used a second time. ctl = on the controller."""
from car import part, S, P, YEL, RED, BLK, GRN, DGRY, ORG, BLU, WOR
DG="#1F7A3A"; TAN="#D8BF86"; LGR="#8C9291"
STOCK={"N20 motor":2,"Dark gray beam 1x10":2,"Red plate 2x8":8,"Yellow beam 1x12":4,"Tan axle pin":7,"Orange wheel":12,"Yellow rubber band":8,
 "Battery block":1,"Remote block":1,"Slide switch":2,"Push button":2,"Stud-to-wire block":4,"Jumper wire":4,
 "Red wire 1x4":4,"Red wire 1x3":3,"Red wire 1x2":3,"Black wire 1x4":4,"Black wire 1x3":3,"Black wire 1x2":3,
 "Green brick 1x4 with holes":16,"Red brick 1x2 with hole":16,"Gray brick 1x1":4,"Red slope 1x2":16,"Blue plate 2x4":8,"Yellow round brick 2x2":2,
 "Black axle, 6 long":3,"Yellow half bushing":16,"Green tile 1x4":4,"Red brick 2x4":6,"Yellow plate 2x6":4}
GR="Green brick 1x4 with holes"; HB="Red brick 1x2 with hole"
SHAFT=9.6; HOLE=1*P+5.8; R_WHEEL=12.0; R_BAND=12.7            # mm
def wire(col,x,y,z,dx,dy,step,**o): n=max(dx,dy); return part("wire",f"{col} wire 1x{n}",x,y,z,dx,dy,3,RED if col=="Red" else BLK,step,**o)
CS=[(2*S,SHAFT,11.0),(6*S,HOLE,11.0),(10*S,HOLE,11.0)]        # what the rubber track runs around
PARTS=[
 # hull
 part("beam","Dark gray beam 1x10",3,0,1,10,1,3,DGRY,1), part("beam","Dark gray beam 1x10",3,7,1,10,1,3,DGRY,1),
 *[part("plate","Red plate 2x8",x,0,4,2,8,1,RED,1) for x in (6,8,10)],
 *[part("plate","Red plate 2x8",x,0,5,2,8,1,RED,2) for x in (5,7,9,11)],
 *[part("beam","Yellow beam 1x12",1,y,6,12,1,3,YEL,3) for y in (0,1,6,7)],
 part("motor","N20 motor",1,0,0,2,4,6,ORG,4,flip=True,mid="L"), part("motor","N20 motor",1,4,0,2,4,6,ORG,4,mid="R"),
 *[part("apin","Tan axle pin",x,y,1,0,0,0,TAN,5,side=s) for x in (6,10) for y,s in ((0,-1),(8,1))],
 *[part("wheel","Orange wheel",x,y,1,0,1,0,WOR,6,side=s,zc=z) for x,z in ((2,SHAFT),(6,HOLE),(10,HOLE)) for y,s in ((-1,-1),(8,1))],
 *[part("band","Yellow rubber band",0,y,0,0,0,0,YEL,7,cs=CS) for y in (-1,8)],
 # layer 1 of the wiring, z 6..9, between the yellow beams
 wire("Black",1,3,6,1,2,8), wire("Black",1,5,6,4,1,8), part("brick","Gray brick 1x1",1,2,6,1,1,3,DGRY,8),
 wire("Red",2,2,6,3,1,9), wire("Red",2,3,6,3,1,9), wire("Red",2,4,6,3,1,9),
 part("battery","Battery block",5,2,6,8,4,3,YEL,10,rot=True),                         # gold studs (5,2) + and (5,5) -, charging hole at the back
 # layer 2, z 9..12
 wire("Black",1,4,9,1,2,11), wire("Red",2,2,9,1,2,11), wire("Red",2,4,9,1,2,11),
 part("brickh",HB,1,2,9,1,2,3,RED,12), part("brickh",GR,3,2,9,1,4,3,GRN,12),
 part("remote","Remote block",4,2,9,2,4,3,BLK,12,rot=True,off=19),                    # in (5,2)+ (5,5)-   out (4,2)+ (4,5)-
 wire("Red",2,1,9,4,1,14), part("brickh",GR,2,6,9,4,1,3,GRN,14),
 # layer 3, z 12..15
 part("switch","Slide switch",2,1,12,1,4,3,BLK,15), wire("Red",5,1,12,1,2,15,off=19),
 # turret and looks
 part("brickh",GR,3,2,12,1,4,3,GRN,17), part("brickh",GR,3,2,15,1,4,3,GRN,17), part("brickh",GR,3,2,18,1,4,3,GRN,17),
 part("axlex","Black axle, 6 long",-1.4,4,18,6,0,0,BLK,17),
 *[part("bushx","Yellow half bushing",x,4,18,0,0,0,YEL,17) for x in (-1.4,2.48,4.02)],
 part("tile","Green tile 1x4",3,2,21,1,4,1,GRN,17),
 *[part("plate","Blue plate 2x4",x,y,9,4,2,1,BLU,18) for y in (-1,7) for x in (1,5,9)],
 *[part("slope1","Red slope 1x2",0,y,12,2,1,3,RED,18) for y in (2,3,4,5)], *[part("slope1","Red slope 1x2",0,y,9,2,1,3,RED,18) for y in (1,6)],
 *[part("slope1","Red slope 1x2",11,y,9,2,1,3,RED,18,rot=True) for y in (2,3,4,5)],
 *[part("round","Yellow round brick 2x2",9,y,9,2,2,3,YEL,18) for y in (2,4)],
 # LEVEL 2
 part("stw","Stud-to-wire block",4,3,9,2,1,3,DG,19,gold=(4,3),hole="+x",wid="L"),
 part("brickh",HB,4,4,9,1,2,3,RED,19), part("brick","Gray brick 1x1",5,2,9,1,1,3,DGRY,19), part("brick","Gray brick 1x1",5,5,9,1,1,3,DGRY,19),   # caps on live studs
 # controller, in its own coordinates (z=0 on the table, wires leave toward the front)
 part("plate","Yellow plate 2x6",0,1,0,2,6,1,YEL,20,ctl=True),
 *[part("brick","Red brick 2x4",0,y,1,2,4,3,RED,20,ctl=True) for y in (0,4)],
 *[part("brickh",GR,0,y,4,1,4,3,GRN,20,ctl=True) for y in (0,4)],
 *[part("button","Push button",1,y,4,1,4,3,BLK,20,ctl=True,bid=b) for y,b in ((0,"left"),(4,"right"))],
 wire("Red",1,3,7,1,2,21,ctl=True,again=True), part("brickh",HB,0,3,7,1,2,3,RED,21,ctl=True),
 part("stw","Stud-to-wire block",0,0,7,2,1,3,DG,21,ctl=True,gold=(1,0),hole="-x",wid="l"),
 part("stw","Stud-to-wire block",0,7,7,2,1,3,DG,21,ctl=True,gold=(1,7),hole="-x",wid="r"),
 part("stw","Stud-to-wire block",0,3,10,2,1,3,DG,21,ctl=True,gold=(1,3),hole="-x",wid="c"),
]
LAST=24
# jumper wires, ends in mm. Tank ends: 2 holes in the back of the right motor, 2 holes in the back of the battery, 1 green block
SOCK={"minus":(24,45.4,15.4),"right":(24,50.0,15.4)}; PORT={"+":(104,21.5,24.0),"-":(104,42.5,24.0)}; LSTW=(48,28,33.6)
CSTW={"l":(0,4,8.5*P),"r":(0,60,8.5*P),"c":(0,28,11.5*P)}      # on the controller
CTL=(25,0,(SHAFT-R_BAND)/P)
def moved(ps,o=CTL):
    import copy
    r=copy.deepcopy(ps)
    for p in r:
        if p.get("ctl"):
            p["x"]+=o[0]; p["y"]+=o[1]; p["z"]+=o[2]
            if "gold" in p: p["gold"]=(p["gold"][0]+o[0],p["gold"][1]+o[1])
    return r
def cables(which=("-","l","r","c"),o=CTL):
    C=lambda k:(CSTW[k][0]+o[0]*S,CSTW[k][1]+o[1]*S,CSTW[k][2]+o[2]*P)
    m,r=SOCK["minus"],SOCK["right"]; q=C("l"); z=C("r"); k=C("c"); p,n=PORT["+"],PORT["-"]
    W={"-":("#2B2D31",[m,(42,45,14.5),(56,44,8),(92,43,6),(112,44,9),(121,43,17),(115,42.5,24),n]),                              # battery - to the right motor
       "-f":("#2B2D31",[m,(42,45,14.5),(56,44,8),(92,43,6),(118,41,6),(140,30,16),(156,28,22)]),   # the same wire, other end still loose
       "l":("#D5262B",[r,(42,50.5,14.5),(56,51,7),(92,52,5),(118,47,4),(150,20,22),(q[0]-14,q[1],q[2]),q]),
       "r":("#2FA64A",[LSTW,(63,28,34.2),(76,27,47),(112,36,56),(150,55,50),(z[0]-14,z[1],z[2]),z]),
       "c":("#F2C21A",[p,(120,21.5,24.5),(146,27,38),(k[0]-14,k[1],k[2]),k])}
    return [part("cable2","Jumper wire",0,0,0,0,0,0,W[w][0],22,wid=w,path=W[w][1]) for w in which]
def at(n,ctl=None):
    """everything in place after step n. Parts taken off at step k are gone from step k on."""
    return [p for p in PARTS if p["step"]<=n and not p.get("off",99)<=n and (ctl is None or bool(p.get("ctl"))==ctl)]
