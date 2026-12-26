"""Traffic light. x,y studs, z plates. Drivers look at it from y<0 (front). USB block's minus end is at the front, plus end at the back."""
from car import part, YEL, RED, BLK, GRN, CLR, LG as GRAY
TOTAL={"Gray baseplate 6x12":1,"USB-C power block":1,"Red brick 2x4":6,"Push button":2,"Red wire 1x4":4,"Red wire 1x3":3,"Black wire 1x3":3,"Black brick 1x3":2,"Green light 1x4":1,"Red + blue light 1x4":1,"Green tile 1x4":4,"Red tile 2x4":1}
LG="#3FA864"
PARTS=[part("plate","Gray baseplate 6x12",0,-1,-1,12,6,1,GRAY,1),
 part("usb","USB-C power block",0,0,0,2,4,3,YEL,1),
 part("brick","Red brick 2x4",2,0,0,2,4,3,RED,2),
 part("button","Push button",4,0,0,4,1,3,BLK,3,who="g"),
 part("tile","Green tile 1x4",4,-1,0,4,1,1,GRN,3),
 part("wire","Red wire 1x4",4,3,0,4,1,3,RED,3),
 part("led4","Green light 1x4",1,0,3,4,1,3,LG,4,plus=(4,0),minus=(1,0),who="g"),
 part("wire","Red wire 1x4",1,3,3,4,1,3,RED,4),
 part("wire","Red wire 1x4",7,0,3,1,4,3,RED,5),
 part("wire","Black wire 1x3",1,0,6,1,3,3,BLK,7),
 part("brick","Black brick 1x3",2,0,6,3,1,3,BLK,7),
 part("wire","Red wire 1x3",2,3,6,3,1,3,RED,7),
 part("led4","Red + blue light 1x4",1,0,9,4,1,3,CLR,8,plus=(4,0),minus=(1,0),who="r",both=True),
 part("wire","Red wire 1x3",2,3,9,3,1,3,RED,8),
 part("button","Push button",4,0,12,1,4,3,BLK,9,who="r"),
 part("tile","Red tile 2x4",2,0,12,2,4,1,RED,9)]
