import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"book.py"),encoding="utf-8").read().split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from rover import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"rshots")'),("Spark Racer: a remote control car","Steerable Rover: a rover you drive with two buttons")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
exec(src)
ORG_=HexColor('#C25A00')
ORDER.append("Jumper wire"); cnt=collections.Counter(p["inv"] for p in PARTS); cnt["Jumper wire"]=3; ORDER.append("Gray brick 1x1"); cnt["Gray brick 1x1"]=4
def num(x,y,n,col,r=13): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
# 1 cover
page[0]+=1; c.setFillColor(HexColor("#F6B26B")); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#FFE3B8")); c.circle(W-110,H-150,46,fill=1,stroke=0)
c.setFillColor(HexColor("#C96F3B")); c.rect(0,0,W,285,fill=1,stroke=0); c.setFillColor(HexColor("#B05C2C")); [c.ellipse(x,y,x+w,y+h,fill=1,stroke=0) for x,y,w,h in ((40,205,120,26),(620,70,130,28),(330,60,90,20),(600,235,90,18),(60,80,80,18))]
c.setFillColor(HexColor("#8A1C10")); c.setFont("F",58); c.drawCentredString(W/2,H-82,"STEERABLE ROVER"); c.setFillColor(INK); c.setFont("F",21); c.drawCentredString(W/2,H-114,"Two motors. Two buttons. You drive!")
draw("cover",50,70,W-100,400); c.setFillColor(white); c.setFont("B",12); c.drawCentredString(W/2,28,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 parts
frame("Find these parts"); cw=(W-2*M)/8; rh=98
for i,k in enumerate(ORDER):
    x=M+(i%8)*cw; y=H-66-(i//8+1)*rh; box(x+3,y,cw-6,rh-6,PALE,None); icon(k,x+(cw-62)/2,y+22,62); c.setFillColor(RED); c.setFont("F",15); c.drawString(x+9,y+rh-24,f"{cnt[k]}x"); c.setFillColor(INK); fs=8.6
    while pdfmetrics.stringWidth(k,"B",fs)>cw-10: fs-=.2
    c.setFont("B",fs); c.drawCentredString(x+cw/2,y+9,k)
y=H-66-3*rh-22; w2=(W-2*M-24)/2
head("For the grown-up helper",M+4,y,14); bullets(["Charge the battery first.","Pick the 3 longest jumper wires, and peel them apart. Any colors work. They are short, so the driver walks or crawls beside the rover.","The rover uses the battery, both motors and both buttons. Take the other builds apart first.","This is a new design. Its fit and wiring were checked on a computer, but nobody has built a real one yet. Step 7 tests the wheels, and steps 14 and 15 test the motors."],M+4,y-19,w2,11.6,3)
x=M+w2+24; box(x-8,34,w2+6,y-16,HexColor("#FFF0EE"),RED,10,1.8); head("Safety",x+4,y-1,14,RED); bullets(["Jumper wires have pointy metal ends. NEVER put them in a wall outlet.","Plug wires into the rover first and the controller last. Don't let loose metal ends touch.","Gold studs carry electricity. Keep coins, keys and foil away.","Keep hair and fingers away from turning wheels.","Unplug the black wire when you finish, and before charging.","Small parts are not for children under 3."],x+4,y-20,w2-14,11.6,3,RED); end()
ST={1:("Put the 2 motors end to end. The gold studs touch in the middle. The rods point out.\nThe BACK of the rover is closest to you. Turn the right motor so its 2 little holes face you.",[("Gold studs in the middle",.40,.92,"gold",BLUE),("2 holes face you",.22,.10,"sock",INK),("Rod",.88,.30,"rod",GREY)]),
 2:("Put the black wire across the 2 FRONT gold studs.\nPut a green block on the left motor's BACK gold stud, gold on gold. Its hole faces you.\nPut 2 red bricks on each end.",[("Black wire",.62,.92,"w",INK),("Hole faces you",.06,.12,"g",GRN)]),
 3:("Now make the back part. Stand 2 green bricks on the table. Press 2 big red bricks on top.\nDon't join it to the motors yet.",[("Back part",.02,.62,"e",RED)]),
 4:("Join them! Put 2 long gray beams across the top. They go from the FRONT edge of the motors to the BACK edge of the red bricks.",[]),
 5:("Press the long red plate across the front. It holds everything together, so push hard!\nAdd 2 blue plates at the back. They make a cargo bed.",[("Push hard!",.76,.90,"f",RED)]),
 6:("Slide the axle through the LAST hole of both green bricks. Push an orange wheel on each end.\nSpin them. They should turn easily.",[("Last hole",.62,.06,"w",ORG_)]),
 7:("Stretch a black tire around each of the other 2 wheels. Push the wheels onto the motor rods.\nLeave a tiny gap, so the wheels don't rub on the motors.",[("Tiny gap",.80,.12,"w",ORG_)]),
 8:("Decorate! Put BLUE slopes on the left and RED slopes on the right. Stack the yellow rounds in the middle.",[("Blue = left side",.0,.92,"b",BLUE),("Red = right side",.76,.90,"r",RED)]),
 9:("Now the controller. Put the battery down with its + side closest to you and its 2 gold studs on the LEFT.\nAdd a red wire at each end. Leave 1 empty stud behind them. Put the short red wire in that same row, in the middle.",[("Gold studs on the LEFT",.10,.95,"gold",RED),("+ side closest to you",.0,.0,"plus",INK),("Charging hole on the right",.62,.0,"usb",GREY)]),
 10:("Fill the 2 front rows with the red bricks with holes.\nPut 2 long red wires in a line behind them, on top of the other wires. Press down hard.",[("2 long red wires",.0,.95,"w",RED)]),
 11:("Put 2 buttons along the front. Put a small red brick behind them, in the middle.\nPut the BLUE slope behind the left button. Put the RED slope behind the right button.",[("Blue button",.0,.28,"b",BLUE),("Red button",.80,.92,"r",RED)]),
 12:("Put 2 green blocks in the middle. Their GOLD studs sit on the buttons' gold studs.\nPut the last green block on the battery's gold stud at the back LEFT corner.\nAll 3 holes point away from you.",[("Holes point away",.66,.96,"g",GRN),("Gold on gold",.0,.95,"c",INK)]),
 14:("Hold the rover up in the air. Press the RED button.\nThe RED side wheel should turn. Either way is fine for now.\nNo? Check the red and black wires.",[("Press me!",.40,.0,"r",RED),("This wheel turns",.76,.30,"w",RED)]),
 15:("Press the BLUE button. ONLY the blue side wheel should turn.\nDid both wheels turn, or none? Pull out the 2 plugs in the right motor and SWAP them.\nDo both wheels go backward? See page 12.",[("Press me!",.0,.42,"b",BLUE),("Only this wheel turns",.0,.92,"w",BLUE)])}
TEST={14:"TEST 1: RED",15:"TEST 2: BLUE"}
def step(n,y0,h):
    x=26; tw=240
    if n in TEST: box(20,y0+3,W-40,h-6,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",44); c.drawString(x+6,y0+h-52,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",44)
    if n in TEST: head(TEST[n],x+nw+18,y0+h-46,17,RED if n==14 else BLUE); ty=y0+h-84
    else: partsbox(n,x+nw+18,y0+h-12,{9:214,11:280}.get(n,214)); ty=y0+h-110
    t,calls=ST[n]; text(t,x+8,ty,tw-8,12.3,"B",INK,1.26)
    ix=x+tw+14; iw=W-34-ix; pj=draw(f"s{n:02d}",ix,y0+8,iw,h-16)
    for lab,fx,fy,k,col in calls:
        ww=pdfmetrics.stringWidth(lab,"B",10.5)+14; callout(lab,min(ix+fx*iw,ix+iw-ww),y0+12+fy*(h-46),pj(meta[f"s{n:02d}"]["pts"][k]),col,w=400)
def pair(a):
    frame(); h=(H-60)/2; step(a,32+h,h-4); c.setStrokeColor(SUN); c.setLineWidth(3); c.line(34,32+h-3,W-34,32+h-3); step(a+1,28,h-4); end()
for a in (1,3,5,7,9,11): pair(a)
# 13 full page: the wires
frame(); c.setFillColor(BLUE); c.setFont("F",44); c.drawString(32,H-68,"13"); box(100,H-94,78,72,PALE); icon("Jumper wire",112,H-74,50); c.setFillColor(INK); c.setFont("F",14); c.drawString(110,H-88,"3x"); head("Plug in the wires",196,H-56,24,BLUE)
c.setFont("B",12.5); c.setFillColor(INK); c.drawString(196,H-78,"Plug in the rover end first. Then plug in the controller end. Push each pin all the way in.")
pj=draw("s13",30,34,470,400); P=meta["s13"]["pts"]
callout("Rover: green block",40,H-150,pj(P["A"]),GRN,10.5,200); callout("Rover: right motor's 2 holes",300,H-140,pj(P["B"]),RED,10.5,220)
callout("Blue button's green block",104,338,pj(P["CA"]),GRN,10.5,200); callout("Red button's green block",190,46,pj(P["CB"]),RED,10.5,200); callout("Corner green block",36,262,pj(P["CC"]),INK,10.5,200)
x=516; box(x,300,W-x-M,196,CREAM,SUN); pj=draw("plug",x+6,306,W-x-M-12,166); head("Look closer",x+14,474,14); Q=meta["plug"]["pts"]; callout("Red",W-M-54,322,pj(Q["B"]),RED,10.5); callout("Black",x+12,322,pj(Q["C"]),INK,10.5)
y=276
for col,a,b in ((GRN,"GREEN WIRE","Green block on the rover to the green block on the BLUE button."),(RED,"RED WIRE","One hole in the right motor to the green block on the RED button."),(INK,"BLACK WIRE","The other hole in the right motor to the corner green block.")):
    c.setFillColor(col); c.roundRect(x,y-8,18,18,4,fill=1,stroke=0); head(a,x+26,y-4,13,col); y=text(b,x+26,y-21,W-x-M-28,12.3)-11
text("Your wires can be other colors. The motor's 2 holes look the same, so just guess! The tests on the next page will tell you.",x,y-4,W-x-M,12,"B",BLUE); end()
pair(14)
# 16 drive
frame(); c.setFillColor(BLUE); c.setFont("F",44); c.drawString(32,H-68,"16"); head("Drive it!",100,H-60,28,BLUE); text("Put the rover on a smooth floor. Stand behind it and hold the controller above it, so the wires stay loose.",250,H-46,W-290,12.8,"B")
bw=(W-2*M-36)/4; BL=HexColor("#0F55C4")
def rov(cx,cy):
    c.setFillColor(HexColor("#6B6B66")); c.rect(cx-11,cy-38,22,62,fill=1,stroke=0); c.setFillColor(BL); c.rect(cx-28,cy+20,28,18,fill=1,stroke=0); c.setFillColor(RED); c.rect(cx,cy+20,28,18,fill=1,stroke=0)
    c.setFillColor(INK); [c.roundRect(cx+s,cy+12,8,34,3,fill=1,stroke=0) for s in (-38,30)]; c.setFillColor(HexColor("#F28A1A")); [c.roundRect(cx+s,cy-40,7,24,3,fill=1,stroke=0) for s in (-20,13)]
def arrow(pts,col=GRN):
    c.setStrokeColor(col); c.setLineWidth(6); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1); (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d
    c.setFillColor(col); p=c.beginPath(); p.moveTo(x1+14*ux,y1+14*uy); p.lineTo(x1-10*uy,y1+10*ux); p.lineTo(x1+10*uy,y1-10*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
for i,(t,b,r,s) in enumerate((("GO!",1,1,"Hold both buttons"),("TURN RIGHT",1,0,"Hold only BLUE"),("TURN LEFT",0,1,"Hold only RED"),("STOP",0,0,"Let go of both"))):
    x=M+i*(bw+12); y0=H-318; box(x,y0,bw,222,PALE,None); cx=x+bw/2; c.setFillColor(INK); c.setFont("F",16); c.drawCentredString(cx,y0+198,t); rov(cx,y0+100)
    if b and r: arrow([(cx,y0+146),(cx,y0+172)])
    elif b or r: k=1 if b else -1; arrow([(cx+k*44*math.sin(a)-0,y0+128+50*math.cos(a)) for a in [j*.12 for j in range(0,11)]])
    for s2,on,col in ((-1,b,BL),(1,r,RED)): c.setLineWidth(3); c.setStrokeColor(col); c.setFillColor(col if on else white); c.circle(cx+s2*22,y0+38,12,fill=1,stroke=1)
    c.setFillColor(INK); c.setFont("B",11.5); c.drawCentredString(cx,y0+10,s)
y=H-344; head("Moon mission",M+4,y,16); y-=24
for n,t in enumerate(["Put the 4 gray 1x1 bricks on the floor. They are moon rocks!","Drive to a rock and stop next to it.","Pick it up and put it in the rover's cargo bed.","Bring all 4 rocks home to the start line. Mission complete!"],1): num(M+4,y,n,GRN if n<4 else RED,11); y=min(text(t,M+36,y-4,330,12.6)-9,y-29)
x=430; bw=W-x-M; box(x,40,bw,H-388+16,CREAM,SUN); head("Driver tips",x+14,H-368,16); bullets(["Tap a button for a tiny turn.","The rover can't back up. Turn it all the way around instead!","Want the left button to turn LEFT? Swap the green and red wires at the controller.","Build a road with books or tape, and drive through it.","All done? Unplug the black wire at the controller."],x+14,H-391,bw-26,12.4,5); end()
# how + fix
frame("How it works, and how to fix it")
def node(x,y,w,h,t,col,fg=white): box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",12.5); c.drawCentredString(x+w/2,y+h/2-4.5,t)
def wire(pts,col):
    c.setStrokeColor(col); c.setLineWidth(4); (x0,y0),(x1,y1)=pts; c.line(x0,y0,x1,y1); d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-11*ux+6*uy,y1-11*uy-6*ux); p.lineTo(x1-11*ux-6*uy,y1-11*uy+6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
cx=W/2; yt=H-112; yb=H-178; node(cx-55,yb-4,110,yt-yb+40,"BATTERY","#F5DE1E",INK)
for s,l1,l2,col,wc,wn in ((-1,"BLUE BUTTON","LEFT MOTOR","#0F55C4",HexColor("#2FA64A"),"green wire"),(1,"RED BUTTON","RIGHT MOTOR","#D01012",RED,"red wire")):
    bx=cx+s*235; node(bx-66,yt-2,132,34,l1,col); node(bx-66,yb-2,132,34,l2,"#F47B12",INK); wire([(cx+s*55,yt+15),(bx-s*66,yt+15)],RED); wire([(bx,yt-2),(bx,yb+32)],wc); wire([(bx-s*66,yb+15),(cx+s*55,yb+15)],INK)
    c.setFont("B",11); c.setFillColor(RED); c.drawCentredString(cx+s*112,yt+22,"+"); c.setFillColor(INK); c.drawCentredString(cx+s*112,yb+22,"black wire to \u2013"); c.setFillColor(wc)
    (c.drawRightString if s<0 else c.drawString)(bx+s*8,(yt+yb+30)/2-4,wn)
y=text("Each motor has its own button. When only one front wheel turns, that side moves ahead and the rover swings around. Tanks steer this way too!",M+8,H-204,W-2*M-16,12.6,"B")-8
for i,(a,b) in enumerate([("Nothing moves","Is the battery charged? Press every block down hard. Check both ends of the black wire."),("Blue turns both wheels, or none","Let go of the buttons. Swap the 2 plugs in the right motor, then test again."),("Both wheels go backward","Unplug the 3 wires at the controller. Turn ONLY the battery around, so its gold studs are on the RIGHT. Put the blocks back the same way, but move the corner green block to the back RIGHT gold stud."),("Only one wheel works","Check that wheel's wire, green block and button."),("A front wheel falls off or slips","Push it on further. You can add a yellow half bushing on the end of the rod to hold it."),("The wheels spin, but it won't go","Check that the black tires are on. Set a few bricks on top of the front to make it heavier."),("It turns slowly or gets stuck","Use a smooth floor, not carpet. Make sure the wires aren't pulling on it."),("Something feels hot","Unplug the black wire right away. Then check every block against the pictures.")]):
    ls=wrap(b,"R",12.2,W-2*M-236); h=max(len(ls)*15.6+12,31)
    if i%2==0: box(M,y-h+13,W-2*M,h,PALE,None,6)
    text(a,M+10,y-4,212,12.2,"B",BLUE); text(b,M+224,y-4,W-2*M-236,12.2); y-=h+1
print("bottom of table",round(y)); end()
c.save(); print("pages",page[0],os.path.getsize(OUT))
