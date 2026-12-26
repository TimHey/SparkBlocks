"""Quiz buzzers as data. x,y in studs, z in plates. Quizmaster sits at y<0 (battery minus side). x=0 is the quizmaster's LEFT (USB end)."""
from car import part, YEL, RED, BLK, GRN, BLU, CLR
STOCK={"Blue beam 1x16":4,"Battery block":1,"Green brick 1x4 with holes":16,"Red brick 2x4":6,"Red wire 1x4":4,"Red wire 1x2":3,"Black wire 1x4":4,"Black wire 1x2":3,"Red brick 1x2 with hole":16,"Green light 1x4":1,"Red + blue light 1x4":1,"Push button":2,"Yellow round brick 2x2":2}
LG="#3FA864"
PARTS=[*[part("beam","Blue beam 1x16",0,y,0,16,1,3,BLU,1) for y in range(4)],
 part("battery","Battery block",4,0,3,8,4,3,YEL,2),
 part("brickh","Green brick 1x4 with holes",0,0,3,4,1,3,GRN,3),
 part("brickh","Green brick 1x4 with holes",0,3,3,4,1,3,GRN,3),
 part("brick","Red brick 2x4",12,0,3,4,2,3,RED,3),
 part("brick","Red brick 2x4",12,2,3,4,2,3,RED,3),
 part("wire","Red wire 1x4",1,3,6,4,1,3,RED,4),
 part("wire","Red wire 1x4",5,3,6,4,1,3,RED,4),
 part("brickh","Red brick 1x2 with hole",9,3,6,2,1,3,RED,4),
 part("wire","Red wire 1x4",11,3,6,4,1,3,RED,4),
 part("led4","Green light 1x4",1,0,6,4,1,3,LG,5,plus=(1,0),minus=(4,0),who=1),
 part("wire","Black wire 1x4",5,0,6,4,1,3,BLK,5),
 part("brickh","Red brick 1x2 with hole",9,0,6,2,1,3,RED,5),
 part("led4","Red + blue light 1x4",11,0,6,4,1,3,CLR,5,plus=(14,0),minus=(11,0),who=2,both=True),
 part("wire","Red wire 1x2",4,3,9,2,1,3,RED,6),
 part("wire","Red wire 1x4",8,3,9,4,1,3,RED,6),
 part("wire","Black wire 1x2",4,0,9,2,1,3,BLK,6),
 part("wire","Black wire 1x4",8,0,9,4,1,3,BLK,6),
 part("button","Push button",1,0,9,1,4,3,BLK,7,who=1),
 part("button","Push button",14,0,9,1,4,3,BLK,7,who=2),
 part("round","Yellow round brick 2x2",7,1,6,2,2,3,YEL,7)]
