"""Builds the steerable tank booklet. Page layout helpers come from the top half of book.py."""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
whole=open(os.path.join(HERE,"book.py"),encoding="utf-8").read(); src=whole.split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from tank import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"kshots")'),("Spark Racer: a remote control car","Steerable Tank: steer it with the remote, or with two buttons")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
exec(src); exec("def remote("+whole.split("def remote(")[1].split("\n\n")[0])
GOLD=HexColor("#9A6B00"); YL=HexColor("#8A6A00"); SKY=HexColor("#BFE6FF")
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def num(x,y,n,col,r=13): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
ST={
 1:("You are BEHIND the tank in almost every picture. Put 2 long gray beams on the table with 6 empty studs between them. Press 3 red plates across, side by side. Leave 3 empty studs at the FRONT and 1 at the BACK.",[("3 empty studs = FRONT",.0,.92,"front",GRN),("1 empty stud = BACK",.76,.02,"back",BLUE)]),
 2:("Press 4 more red plates on top. Start at the very BACK edge. They hold the first 3 together, like bricks in a wall. 2 empty studs are left at the FRONT.",[("2 empty studs",.0,.92,"front",GRN),("Start here",.30,.0,"back",BLUE)]),
 3:("Add 4 long yellow beams. Put 2 along the LEFT edge and 2 along the RIGHT edge. Line them up with the BACK. They stick out 4 studs past the red plates at the FRONT.",[("Sticks out 4 studs",.62,.94,"out",YL)]),
 4:("Hold the tank up. Push the 2 motors up UNDER the yellow beams, at the very FRONT. The rods point out. The gold studs meet in the middle. Push hard!",[("4 gold studs in the middle",.0,.94,"gold",GOLD),("Rod points out",.76,.40,"rodr",GREY)]),
 5:("Turn the tank to see its RIGHT side. Push a tan pin into the 3rd hole from the FRONT of the gray beam, and one into the 3rd hole from the BACK. The + end sticks out. Do the same on the LEFT side.",[("3rd from the front",.66,.0,"a",BLUE),("3rd from the back",.06,.0,"b",BLUE)]),
 6:("Push an orange wheel onto each tan pin and each motor rod. That makes 6 wheels. Leave a tiny gap so they don't rub. The 4 wheels on the pins should spin freely.",[("Motor wheel",.72,.0,"m",YL)]),
 7:("Now the tracks! Stretch a rubber band around all 3 wheels on one side. It sits in the grooves. Then do the other side. Roll the tank a little to help the bands sit straight.",[("Rubber track",.30,.90,"t",YL)]),
 8:("Look from BEHIND and from above. Put a small BLACK wire across the 2 gold studs at the very FRONT.\nPut the long BLACK wire on the RIGHT, next to it. Put a gray 1x1 brick on the LEFT.",[("Small black wire",.52,.94,"a",INK),("Long black wire",.76,.76,"b",INK),("Gray brick",.0,.90,"g",GREY)]),
 9:("Put 3 RED 1x3 wires side by side, just behind the small black wire. Now the space between the yellow beams is full.",[("3 red wires",.0,.92,"r",RED)]),
 10:("Unplug the charger first! Press the battery on right behind the wires. The charging hole goes at the BACK. The gold studs go toward the FRONT, with + on the LEFT.",[("+ on the LEFT",.0,.88,"plus",RED),("\u2013 on the RIGHT",.74,.80,"minus",INK),("Charging hole",.10,.02,"usb",BLUE)]),
 11:("Add 3 small wires at the FRONT.\nBLACK: in the front row, on the RIGHT side of the middle.\nRED: 2 of them end to end, right behind it.",[("Black",.56,.94,"b",INK),("Red",.10,.94,"r1",RED),("Red",.80,.78,"r2",RED)]),
 12:("Put a small red brick next to the black wire. Put a green brick across, right behind the red wires.\nThen add the REMOTE block. Its + goes on the LEFT. Its black eye sits next to the green brick.",[("Remote's eye",.0,.92,"eye",BLUE),("+ on the LEFT",.0,.16,"plus",RED),("Green brick",.74,.84,"wall",GRN)]),
 13:("Turn the tank to see its LEFT side. Hold it up off the table. Point the remote at the black eye and press any button. The LEFT track should run. The TOP of the track should move toward the FRONT.\nPress again to stop it. Not working? See page 19.",[("LEFT track runs",.0,.04,"track",GRN),("Point here",.10,.92,"eye",BLUE)]),
 14:("Make sure the track is stopped. Put the long RED wire on the LEFT side. Put a green brick on the RIGHT side, in the same place.",[("Long red wire",.0,.86,"r",RED),("Green brick",.74,.78,"g",GRN)]),
 15:("Put the slide switch across the FRONT, on top of the red wires. One end sits on the LONG red wire.\nPut a small RED wire next to the remote's eye. It goes from the long red wire to the remote block.",[("Slide switch",.50,.94,"sw",BLUE),("Small red wire",.0,.84,"r",RED)]),
 16:("Hold the tank up again. Slide the switch. The RIGHT track should run. Slide it back to stop.\nNow try both: switch on, then press the remote. Both tracks run!",[("Slide me",.0,.92,"sw",BLUE),("RIGHT track runs",.72,.02,"track",GRN)]),
 17:("Switch off. Stack 3 green bricks on the green wall. Put the green tile on top.\nPut a yellow bushing on one end of the axle. That is the tip. Slide a second one on, up to the wall. Push the axle through the top middle hole. Lock it with the third.",[("Third bushing locks it",.0,.86,"bush",YL),("Tip",.88,.70,"gun",YL),("3 more green bricks",.74,.44,"wall",GRN)]),
 18:("Turn the tank to look at its FRONT. Put 3 blue plates over each track.\nFRONT: 4 red slopes in the middle, and 1 lower down on each side.\nBACK: 4 red slopes, with 2 yellow rounds next to them.",[("Blue plates",.0,.10,"f",BLUE),("4 slopes",.80,.10,"s",RED),("1 lower down",.50,.0,"s1",RED),("4 slopes at the BACK",.0,.80,"b",RED),("Yellow rounds",.36,.94,"d",YL)]),
 19:("Slide the switch off. Take off the small red wire and the REMOTE block. Keep them safe.\nPut a green block behind the green wall. Its GOLD stud touches the wall and its hole points BACK. Fill in 1 red brick and 2 gray bricks like this.",[("Gold stud here, hole points back",.0,.92,"g",GRN),("Red brick",.76,.88,"r",RED),("Gray",.02,.30,"c1",GREY),("Gray",.84,.40,"c2",GREY)]),
 20:("Now make the controller. Put 2 big red bricks on the yellow plate, end to end.\nPut 2 green bricks in the far row. Put the 2 push buttons in the row closest to you.",[("LEFT button",.0,.12,"b",RED),("RIGHT button",.40,.0,"b2",BLUE)]),
 21:("Use the small RED wire you just took off the tank. It joins the 2 buttons in the middle. Put a small red brick behind it.\nAdd 3 green blocks. Their GOLD studs are on YOUR side. Their holes point away from you.",[("Red wire",.52,.02,"w",RED),("Gold stud on your side",.0,.10,"l",GOLD),("On top of the red wire",.0,.92,"g",GRN)]),
 22:("Turn the tank UPSIDE DOWN, with its BACK closest to you. Look for the 2 little holes in the motor that face you.\nPlug a BLACK wire into one hole and a RED wire into the other. The 2 holes look the same, so just pick. Let both wires hang out at the BACK.",[]),
 23:("Turn the tank the right way up. Look at the 2 holes beside the charging hole.\nBLACK loose end: RIGHT hole.\nYELLOW: LEFT hole to the MIDDLE green block.\nGREEN: tank's green block to the RIGHT green block.\nRED loose end: LEFT green block.",[]),
 24:("Hold the tank up. Press the LEFT button: the RIGHT track runs. Press the RIGHT button: the LEFT track runs. Yes, they cross over! Pushing one side forward turns the tank the other way.\nNot like that? See page 19.",[]),
}
TEST={13:"TEST 1: REMOTE",16:"TEST 2: SWITCH",24:"TEST 3: BUTTONS"}
def step(n,x):
    w=(W-28)/2; ix=x+16; iw=w-32
    if n in TEST: box(x+8,40,w-16,H-28-34,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",46); c.drawString(ix,H-72,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",46)
    if n in(22,23):
        box(ix+nw+14,H-104,78,78,PALE); icon("Jumper wire",ix+nw+27,H-84,52); c.setFillColor(INK); c.setFont("F",14); c.drawString(ix+nw+24,H-98,"2x"); text("Use the longest wires. Any colors work. Just follow the same path.",ix+nw+102,H-42,iw-nw-(186 if n==22 else 106),11,"R",GREY)
    else: partsbox(n,ix+nw+14,H-26,iw-nw-14)
    if n in TEST: head(TEST[n],ix+nw+14,H-62,19,GRN)
    if n==21: text("The red wire is the one from the tank.",ix+nw+232,H-46,iw-nw-232,10.5,"B",RED)
    if n==19: c.setFillColor(GRN); c.roundRect(ix+iw-56,H-104,56,78,8,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",12); c.drawCentredString(ix+iw-28,H-52,"LEVEL"); c.setFont("F",32); c.drawCentredString(ix+iw-28,H-86,"2")
    t,calls=ST[n]; size=12.3; lines=wrap(t,"B",size,iw); base=48+(len(lines)-1)*size*1.28; text(t,ix,base,iw,size,"B",INK,1.28)
    py=base+22; ph=H-116-py; pj=draw(f"s{n:02d}",ix+4,py+8,iw-8,ph-10); pt=meta[f"s{n:02d}"]["pts"]
    for lab,fx,fy,k,col in calls:
        ls=wrap(lab,"B",10.5,80); ww=max(pdfmetrics.stringWidth(l,"B",10.5) for l in ls)+14; callout(lab,min(ix+fx*iw,ix+iw-ww),py+fy*(ph-24),pj(pt[k]),col)
    return ix,iw,py,ph,pj,pt
def pair(a,extra=None):
    frame(); r=[step(a,14)]; c.setStrokeColor(SUN); c.setLineWidth(3); c.line(W/2,44,W/2,H-30); r.append(step(a+1,W/2)); extra and extra(r); end()
def topview(cx,cy,l,r,k=1.0,bk=False):
    c.saveState(); c.translate(cx,cy); c.scale(k,k); c.setLineWidth(1)
    for s,on in ((-1,l),(1,r)):
        c.setFillColor(HexColor("#F2C21A") if on else HexColor("#B9BEC6")); c.setStrokeColor(INK); c.roundRect(s*29-7,-36,14,72,6,fill=1,stroke=1)
        if on: c.setFillColor(GRN); p=c.beginPath(); p.moveTo(s*29-6,2); p.lineTo(s*29+6,2); p.lineTo(s*29,15); p.close(); c.drawPath(p,fill=1,stroke=0)
    c.setFillColor(HexColor("#0F55C4")); c.setStrokeColor(INK); c.rect(-22,-32,44,64,fill=1,stroke=1); c.setFillColor(HexColor("#2E9A3F")); c.rect(-14,2,28,14,fill=1,stroke=1); c.setFillColor(INK); c.rect(-2.5,16,5,34,fill=1,stroke=0); c.restoreState()
def arrow(pts,col=GRN,lw=6):
    c.setStrokeColor(col); c.setLineWidth(lw); c.setLineJoin(1); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1); (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d
    c.setFillColor(col); p=c.beginPath(); p.moveTo(x1+13*ux,y1+13*uy); p.lineTo(x1-10*uy,y1+10*ux); p.lineTo(x1+10*uy,y1-10*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
def curve(cx,cy,sg): arrow([(cx+sg*(52-52*math.cos(a)),cy+52*math.sin(a)) for a in [j*.12 for j in range(11)]])
# 1 cover
page[0]+=1; c.setFillColor(HexColor("#7CC8F5")); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#FFE27A")); c.circle(W-84,H-150,34,fill=1,stroke=0)
c.setFillColor(HexColor("#8FCB6B")); c.ellipse(-160,60,420,330,fill=1,stroke=0); c.ellipse(420,40,960,340,fill=1,stroke=0); c.setFillColor(HexColor("#6FB54A")); c.ellipse(120,20,720,270,fill=1,stroke=0); c.rect(0,0,W,150,fill=1,stroke=0)
c.setFillColor(HexColor("#B98A55")); c.rect(0,38,W,104,fill=1,stroke=0); c.setFillColor(HexColor("#A67845")); [c.ellipse(x,y,x+w,y+9,fill=1,stroke=0) for x,y,w in ((40,110,60),(220,60,50),(420,120,44),(600,70,70),(710,118,44))]
c.setFillColor(white); c.setFont("F",62); c.drawCentredString(W/2,H-82,"STEERABLE TANK"); c.setFillColor(INK); c.setFont("F",20); c.drawCentredString(W/2,H-112,"Two motors. Two tracks. You steer it with the remote!")
draw("cover",120,58,W-270,H-196); remote(W-106,176,1.2); c.setFillColor(white); c.setFont("B",13); c.drawCentredString(W/2,14,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 grown-ups
frame("For the grown-up helper"); y=H-86; cw=(W-2*M-30)/2; x2=M+4+cw+26
head("How the steering works",M+4,y)
yy=bullets(["Level 1, no wires: the slide switch runs the right track. The remote turns the left track on and off. Both tracks on = straight. Only the right track on = turn left.","All the remote's buttons do the same thing. The remote block can't tell them apart, so there is no left button, right button or stop button. The tank turns left only. To go right, keep turning until it points that way.","To stop, pick the tank up and slide the switch. If the left track is still running, press the remote too.","Level 2, on wires: a small controller with 2 buttons can go straight, turn left, turn right and stop. It can't reverse."],M+4,y-22,cw,12.9,6)
head("Good to know before you start",M+4,yy-7)
bullets(["This is a new design. Its fit, wiring and part counts were checked on a computer, but nobody has built a real one yet. Please do the 3 tests, at steps 13, 16 and 24.","It uses the battery, both motors and the remote. Take the other builds apart first.","The jumper wires in Level 2 are short. The driver walks right behind the tank.","Charge the battery first, then unplug the charger."],M+4,yy-29,cw,12.9,6)
box(x2-10,46,cw+10,H-110,HexColor("#FFF0EE"),RED,12,2); head("Safety",x2+4,y-10,16,RED)
bullets(["The remote has a coin battery inside. Swallowing one can badly hurt a child in two hours. Keep its cover closed tight. If one is swallowed, get emergency help right away.","Level 2: take the remote block off BEFORE you plug in any wires. With it on, two swapped wires can short-circuit the battery.","Jumper wires have pointy metal ends. NEVER put them in a wall outlet. Don't let loose ends touch each other.","Plug and unplug wires only with the buttons up. Unplug all 4 wires when you finish, and before charging.","Gold studs carry electricity. Never lay metal, such as coins, keys or foil, across them.","If anything feels hot, slide the switch off and unplug the wires. Then lift off the remote block.","Keep hair, fingers and sleeves away from the wheels and tracks. Rubber bands can snap.","Drive on the floor, away from stairs, water and pets. Small parts are not for children under 3."],x2+4,y-36,cw-18,13,8,RED); end()
# 3 parts
frame("Find these parts"); L1=collections.Counter(p["inv"] for p in PARTS if p["step"]<19); L2=collections.Counter(p["inv"] for p in PARTS if p["step"]>=19 and not p.get("again")); L2["Jumper wire"]=4
NOTE={"Black axle, 6 long":"48 mm long","Remote control":"","Jumper wire":"the 4 longest"}
def grid(items,cols,y0,rh,ic):
    cwid=(W-2*M)/cols
    for i,(k,n) in enumerate(items):
        x=M+(i%cols)*cwid; y=y0-(i//cols+1)*rh; box(x+3,y,cwid-6,rh-6,PALE,None)
        if k=="Remote control": remote(x+cwid/2-10,y+26,.44)
        else: icon(k,x+(cwid-ic)/2,y+25,ic)
        c.setFillColor(RED); c.setFont("F",15); c.drawString(x+8,y+rh-23,f"{n}x"); note=NOTE.get(k); fs=8.4; ls=wrap(k,"B",fs,cwid-10); yy=y+(17.5 if (note or len(ls)>1) else 11); c.setFillColor(INK); c.setFont("B",fs)
        for l in ls: c.drawCentredString(x+cwid/2,yy,l); yy-=9.6
        if note: c.setFont("R",8.2); c.setFillColor(GREY); c.drawCentredString(x+cwid/2,yy,note)
I1=[(k,L1[k]) for k in ORDER if L1[k]]+[("Remote control",1)]; I2=[(k,L2[k]) for k in list(ORDER)+["Jumper wire"] if L2[k]]
head("Level 1: the tank",M+4,H-76,14); grid(I1,9,H-82,100,58); y=H-82-100*(-(-len(I1)//9))-18; head("Level 2: extra parts for the two-button controller",M+4,y,14,GRN); grid(I2,9,y-6,100,58); print("parts page bottom",round(y-6-100*(-(-len(I2)//9)))); end()
# 4 before you build
frame("Before you build"); y=H-92; head("Know your tank",M+4,y,17); pj=draw("sides",M+4,106,384,350); pt=meta["sides"]["pts"]
callout("Gun = FRONT",M+286,440,pj(pt["front"]),GRN,13,120); callout("LEFT side",M+4,330,pj(pt["left"]),RED,12); callout("RIGHT side",M+308,170,pj(pt["right"]),BLUE,12); callout("BACK, with the charging hole",M+10,112,pj(pt["back"]),GREY,12,130)
callout("Remote's eye",M+4,400,pj(pt["eye"]),INK,11)
text("LEFT and RIGHT mean YOUR left and right when you stand behind the tank. The slide switch hides in front of the green wall.",M+6,84,380,12.8,"B")
x=444; head("Four builder rules",x,y,17); y-=36
for n,(h,t) in enumerate([("Blue glow = new part","Every new part has a blue line around it."),("Gold studs are magic","Gold studs carry electricity. Put them in just the right spots."),("Match the + and \u2013","The battery and the remote block only work the right way around."),("Press down hard","Loose blocks are the number one reason things don't work.")],1):
    c.setFillColor(SUN); c.circle(x+18,y-8,18,fill=1,stroke=0); c.setFillColor(INK); c.setFont("F",19); c.drawCentredString(x+18,y-15,str(n)); head(h,x+48,y,15); text(t,x+48,y-19,258,13); y-=84
end()
for a in range(1,18,2): pair(a)                                    # 5-13
# 14 drive with the remote
frame("Drive it with the remote!"); bw=236
for i,(t,l,r,s) in enumerate((("TURN LEFT",0,1,"Only the RIGHT track runs"),("GO STRAIGHT",1,1,"Both tracks run"))):
    x=M+4+i*(bw+66); box(x,H-272,bw,196,PALE,None); cx=x+bw/2; c.setFillColor(INK); c.setFont("F",17); c.drawCentredString(cx,H-98,t); topview(cx,H-192,l,r,.95)
    if l: arrow([(cx,H-138),(cx,H-122)])
    else: curve(cx-8,H-142-22,-1) if 0 else arrow([(cx-14-44*math.sin(a),H-176+44*math.cos(a)) for a in [j*.12 for j in range(1,10)]])
    c.setFillColor(INK); c.setFont("B",12); c.drawCentredString(cx,H-262,s)
xm=M+4+bw+33; arrow([(xm-20,H-150),(xm+12,H-150)],RED); arrow([(xm+20,H-196),(xm-12,H-196)],RED); c.setFillColor(RED); c.setFont("F",12); c.drawCentredString(xm,H-136,"press"); c.drawCentredString(xm,H-216,"press")
remote(W-118,H-256,1.35); c.setFillColor(INK); c.setFont("B",11.5); c.drawCentredString(W-87,H-272,"Any button works")
y=H-300; x=M+4
for n,(h,t) in enumerate([("Put it on a smooth floor","Stand behind the tank. Give it lots of room."),("Slide the switch on","The tank turns left, around and around. If it goes straight, press the remote once."),("Aim, then press!","When the tank points where you want to go, press the remote. Now it drives straight."),("Turn again","Press once more and it turns left. To go right, wait until it has turned nearly all the way around."),("Stop","Pick it up and slide the switch off. Is one track still running? Press the remote.")],1):
    num(x,y-4,n,GRN if n<5 else RED,12); head(h,x+34,y,13.5); y=text(t,x+34,y-15.5,336,11.9)-7.5
print("drive text bottom",round(y)); bx=422; box(bx,40,W-bx-M,252,CREAM,SUN); head("Tank missions",bx+14,268,16)
yy=bullets(["Draw a parking spot with tape. Can you stop inside it?","Set up 3 toys. Drive to each one, in order.","Build a road with books. Get through without a bump.","Knock over a tower of plain bricks!"],bx+14,246,W-bx-M-26,12.3,5,GRN)
head("Remote tip",bx+14,yy-8,14); text("The black eye looks out of the BACK of the tank. If the tank faces you and won't listen, hold the remote up high or walk around behind it.",bx+14,yy-25,W-bx-M-28,12); text("Want to stop and turn right too? Try Level 2!",bx+14,54,W-bx-M-28,12.5,"B",GRN); end()
pair(19); pair(21,lambda r:(lambda ix,iw,py,ph,pj,pt:(callout("RED in one hole",ix+iw*.30,py+ph-34,pj(pt["l"]),RED),callout("BLACK in the other",ix+2,py+ph-60,pj(pt["m"]),INK),callout("Loose ends hang out the BACK",ix+iw*.42,py+2,pj(pt["free"]),GREY),box(ix+iw-78,H-104,78,78,CREAM,SUN,8,2),draw("holes",ix+iw-73,H-90,68,60),c.setFillColor(INK),c.setFont("B",9),c.drawCentredString(ix+iw-39,H-99,"The 2 holes")))(*r[1]))   # 15, 16
# 17 plug in and test
def ex(r):
    ix,iw,py,ph,pj,pt=r[0]; callout("Tank's green block",ix+2,py+ph-44,pj(pt["t"]),GRN); callout("YELLOW: LEFT hole",ix+2,py+ph*.52,pj(pt["p"]),YL); callout("BLACK: RIGHT hole",ix+iw-88,py+ph*.24,pj(pt["n"]),INK)
    callout("GREEN: right",ix+iw*.50,py+2,pj(pt["r"]),GRN); callout("YELLOW: middle",ix+iw*.44,py+ph*.13,pj(pt["c"]),YL); callout("RED: left",ix+2,py+ph*.33,pj(pt["l"]),RED)
    ix,iw,py,ph,pj,pt=r[1]; callout("LEFT button",ix+2,py+4,pj(pt["bl"]),RED); callout("RIGHT button",ix+iw*.42,py+2,pj(pt["br"]),BLUE); callout("LEFT button runs this track",ix+iw-94,py+ph*.22,pj(pt["tr"]),RED); callout("RIGHT button runs this one",ix+2,py+ph*.62,pj(pt["tl"]),BLUE)
pair(23,ex)
# 18 drive with buttons
frame("Drive it with two buttons!"); text("Put the tank on a smooth floor. Stand behind it. Hold the controller over the tank so the wires stay loose.",M+6,H-78,W-2*M-12,12.8,"B"); bw=(W-2*M-36)/4
for i,(t,bl,br,s) in enumerate((("GO!",1,1,"Hold both buttons"),("TURN LEFT",1,0,"Hold only LEFT"),("TURN RIGHT",0,1,"Hold only RIGHT"),("STOP",0,0,"Let go of both"))):
    x=M+i*(bw+12); y0=H-316; box(x,y0,bw,222,PALE,None); cx=x+bw/2; c.setFillColor(INK); c.setFont("F",16); c.drawCentredString(cx,y0+200,t); topview(cx,y0+110,br,bl,.88)
    if bl and br: arrow([(cx,y0+162),(cx,y0+178)])
    elif bl or br: k=-1 if bl else 1; arrow([(cx+k*(12+44*math.sin(a)),y0+122+44*math.cos(a)) for a in [j*.12 for j in range(1,10)]])
    for s2,on,col in ((-1,bl,RED),(1,br,BLUE)): c.setLineWidth(3); c.setStrokeColor(col); c.setFillColor(col if on else white); c.circle(cx+s2*22,y0+42,12,fill=1,stroke=1); c.setFillColor(white if on else col); c.setFont("F",11); c.drawCentredString(cx+s2*22,y0+38,"L" if s2<0 else "R")
    c.setFillColor(INK); c.setFont("B",11.5); c.drawCentredString(cx,y0+12,s)
y=H-346; head("Driver tips",M+4,y,16); bullets(["Tap a button for a tiny turn. Hold it for a big one.","The tank can't back up. Turn it all the way around instead.","Pick the tank up and turn it by hand if the wires get twisted.","Race the clock! How fast can you drive around a chair and come home?"],M+4,y-24,330,12.8,7)
x=400; box(x,40,W-x-M,y-22,CREAM,SUN); head("Back to the remote",x+14,y-8,16); yy=y-32
for n,t in enumerate(["Unplug all 4 wires. Do this first!","Take off the green block, the red brick and the 2 gray bricks behind the green wall.","Put the REMOTE block back. + goes on the LEFT. Its eye sits next to the wall.","Take the small red wire off the controller. Put it back next to the eye, like step 15."],1): num(x+14,yy+1,n,RED if n==1 else GRN,11); yy=text(t,x+46,yy-3,W-x-M-60,12.5)-10
print("back to remote bottom",round(yy)); end()
# 19 trouble
frame("Fix-it page"); rows=[("Nothing works","Charge the battery, then unplug the charger. Press every block down hard. The battery can fall asleep. Lift off the remote block and press it back on."),
 ("The remote does nothing","Pull out the remote's plastic tab. Point it at the black eye from BEHIND the tank, up close. Check that the remote block's + is on the LEFT. Check steps 9 to 11."),
 ("The switch does nothing","Check that the long red wire, the switch and the small red wire line up like step 15. Gold must sit on gold."),
 ("Both tracks run backward","Don't move any wires. Just make the back the new front! Pull out the gun and push it in from the other side. Now it turns RIGHT instead of left."),
 ("A wheel slips or falls off","Push it on further. You can add a yellow half bushing on the end of a motor rod to hold it."),
 ("The band pops off, or the tank slips","Make sure the band sits in the groove of all 3 wheels. For more grip, add a second band on each side."),
 ("The tank won't turn","Use a smooth, hard floor. Check that nothing rubs. Charge the battery."),
 ("Level 2: LEFT button runs its track backward, or RIGHT does nothing","Let go of both buttons. Turn the tank over. Swap the 2 plugs in the motor, then test again."),
 ("Level 2: both tracks run backward","Let go of both buttons. Swap the 2 plugs beside the charging hole."),
 ("Something feels hot","Slide the switch off. Unplug the wires. Lift off the remote block. Then check every block against the pictures.")]
y=H-80
for i,(a,b) in enumerate(rows):
    ls=wrap(b,"R",13,W-2*M-262); la=wrap(a,"B",13,226); h=max(len(ls),len(la))*16.7+14
    if i%2==0: box(M,y-h+13,W-2*M,h,PALE,None,6)
    text(a,M+12,y-4,226,13,"B",BLUE); text(b,M+248,y-4,W-2*M-262,13); y-=h+2
print("fix bottom",round(y)); assert y>22,y
end()
# 20 circuit
frame("How the electricity flows")
def node(x,y,w,h,t,col,fg=white,sub=None):
    box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",12); c.drawCentredString(x+w/2,y+h/2+(3 if sub else -5),t)
    if sub: c.setFont("B",9.5); c.drawCentredString(x+w/2,y+h/2-12,sub)
def wire(pts,col): arrow(pts[:-1]+[(pts[-1][0]-11*((pts[-1][0]>pts[-2][0])-(pts[-1][0]<pts[-2][0])),pts[-1][1]-11*((pts[-1][1]>pts[-2][1])-(pts[-1][1]<pts[-2][1])))],col,4)
def lane(yb,rows,title):
    head(title,M+18,yb+137,14,BLUE); node(M+16,yb,104,130,"BATTERY","#F5DE1E",INK); r=M+120
    for y,(a,s,ac,b) in zip((yb+90,yb+10),rows):
        wire([(r,y+17),(250,y+17)],RED); node(250,y-4,150,42,a,ac,white,s); wire([(400,y+17),(470,y+17)],RED); node(470,y-4,130,42,b,"#F47B12",INK)
        c.setStrokeColor(INK); c.setLineWidth(4); c.line(600,y+17,680,y+17)
    wire([(680,yb+107),(680,yb-17),(68,yb-17),(68,yb)],INK)
    c.setFont("B",11); c.setFillColor(RED); [c.drawString(r+5,y+24,"+") for y in (yb+90,yb+10)]; c.setFillColor(INK); c.setFont("B",11.5); c.drawCentredString(360,yb-13,"back to the \u2013 side")
lane(H-238,(("REMOTE BLOCK","works with a remote press","#41454F","LEFT MOTOR"),("SLIDE SWITCH","works with your finger","#41454F","RIGHT MOTOR")),"Level 1")
lane(H-414,(("LEFT BUTTON","hold it down","#D01012","RIGHT MOTOR"),("RIGHT BUTTON","hold it down","#0F55C4","LEFT MOTOR")),"Level 2")
y=text("Electricity leaves the battery's + side, does a job, and comes back to the \u2013 side. A path with no gaps is called a circuit. A switch or a button makes a gap. No path, no power!",M+10,150,W-2*M-20,12.8,"B")-5
text("Real tanks have no steering wheel for their tracks. They steer by running one track faster than the other. Your tank does the same thing. Each motor has its own path, so one track can run while the other one rests. The track that rests holds still, and the tank swings around it.",M+10,y,W-2*M-20,12.8); end()
c.save(); print("pages",page[0],"bytes",os.path.getsize(OUT))
