"""The car as data. Units: x,y in studs (8 mm), z in plates (3.2 mm).
x: 0 = FRONT (USB end) .. 10 = REAR.  y: 0 = driver's LEFT (battery minus) .. 4 = driver's RIGHT (battery plus).
Each part: kind, name, x, y, z, dx, dy, dz, color, step, opts
"""
S = 8.0; P = 3.2
def part(kind, inv, x, y, z, dx, dy, dz, color, step, **o):
    return dict(kind=kind, inv=inv, x=x, y=y, z=z, dx=dx, dy=dy, dz=dz, color=color, step=step, **o)

YEL="#F5DE1E"; RED="#D01012"; BLK="#24262B"; GRN="#2E9A3F"; DGRY="#6B6B66"; ORG="#F47B12"; BLU="#0F55C4"; CLR="#DDEBF3"; LG="#A3A8A6"; WOR="#F28A1A"

# part names used in the inventory check -> how many the two kits hold together
STOCK = {
 "Gray baseplate 6x12":1, "Dark gray beam 1x10":2, "Red brick 1x2 with hole":16, "Battery block":1, "N20 motor":2,
 "Yellow half bushing":16, "Black axle, 6 long":3, "Orange wheel":12, "Yellow rubber band":8, "Green brick 1x4 with holes":16,
 "Crossover block":1, "Red wire 1x2":3, "Black wire 1x2":3, "Black wire 1x4":4, "White light 1x2":2, "Black slope 2x2":1,
 "Green tile 1x4":4, "Slide switch":2, "Red brick 2x4":6, "Remote block":1, "Clear panel 1x2":12, "Yellow round brick 2x2":2,
}

PARTS = [
 part("plate","Gray baseplate 6x12",-1,-1,-1,12,6,1,LG,1,bench=True),
 part("beam","Dark gray beam 1x10",0,0,0,10,1,3,DGRY,1),
 part("beam","Dark gray beam 1x10",0,3,0,10,1,3,DGRY,1),
 part("brickh","Red brick 1x2 with hole",3,1,0,1,2,3,RED,2),
 part("brickh","Red brick 1x2 with hole",9,1,0,1,2,3,RED,2),
 part("battery","Battery block",0,0,3,8,4,3,YEL,3),
 part("motor","N20 motor",8,0,3,2,4,6,ORG,4),
 part("bush","Yellow half bushing",9,4,6,0,0,0,YEL,4),
 part("axle","Black axle, 6 long",1,-1,1.8,0,6,0,BLK,5),
 part("axle","Black axle, 6 long",7,-1,1.8,0,6,0,BLK,5),
 part("wheel","Orange wheel",1,-1,1.8,0,1,0,WOR,6,side=-1),
 part("wheel","Orange wheel",7,-1,1.8,0,1,0,WOR,6,side=-1),
 part("wheel","Orange wheel",1,4,1.8,0,1,0,WOR,6,side=1),
 part("wheel","Orange wheel",7,4,1.8,0,1,0,WOR,6,side=1),
 # layer 1 (z 6..9)
 part("brickh","Green brick 1x4 with holes",0,0,6,1,4,3,GRN,7),
 part("cross","Crossover block",1,0,6,2,4,3,BLK,7),
 part("brickh","Green brick 1x4 with holes",3,0,6,1,4,3,GRN,8),
 part("brickh","Green brick 1x4 with holes",4,0,6,1,4,3,GRN,8),
 part("brickh","Green brick 1x4 with holes",5,0,6,1,4,3,GRN,8),
 part("wire","Black wire 1x2",6,0,6,2,1,3,BLK,9),
 part("wire","Red wire 1x2",6,3,6,2,1,3,RED,9),
 part("brickh","Red brick 1x2 with hole",6,1,6,1,2,3,RED,9),
 part("brickh","Red brick 1x2 with hole",7,1,6,1,2,3,RED,9),
 # layer 2 (z 9..12)
 part("led","White light 1x2",1,0,9,2,1,3,CLR,10,plus=(1,0),minus=(2,0)),
 part("led","White light 1x2",1,3,9,2,1,3,CLR,10,plus=(2,3),minus=(1,3)),
 part("slope2","Black slope 2x2",1,1,9,2,2,3,BLK,11),
 part("tile","Green tile 1x4",0,0,9,1,4,1,GRN,11),
 part("wire","Black wire 1x4",3,0,9,4,1,3,BLK,12),
 part("switch","Slide switch",3,3,9,4,1,3,BLK,12,sid="lights"),
 part("brick","Red brick 2x4",3,1,9,4,2,3,RED,12),
 # layer 3 links
 part("wire","Black wire 1x2",2,0,12,2,1,3,BLK,13),
 part("wire","Red wire 1x2",2,3,12,2,1,3,RED,13),
 # rear: remote, engine switch, link
 part("remote","Remote block",7,0,9,2,4,3,BLK,15),
 part("switch","Slide switch",9,0,9,1,4,3,BLK,16,sid="engine"),
 part("wire","Red wire 1x2",8,3,12,2,1,3,RED,17),
 # looks
 part("panel","Clear panel 1x2",3,1,12,1,2,6,CLR,19),
 part("round","Yellow round brick 2x2",4,0,12,2,2,3,YEL,19),
 part("band","Yellow rubber band",0,4,0,0,0,0,YEL,20),
]
