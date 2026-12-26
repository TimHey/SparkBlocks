"""Builds the police car booklet. Page layout helpers come from the top half of book.py."""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"book.py"),encoding="utf-8").read().split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from police import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"pshots")'),("Spark Racer: a remote control car","Police Car: siren, flashing light and headlights that come on in the dark")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
exec(src)
whole=open(os.path.join(HERE,"book.py"),encoding="utf-8").read(); exec("def remote("+whole.split("def remote(")[1].split("\n\n")[0])
GOLD=HexColor("#9A6B00"); NAVY=HexColor("#14284F")
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def num(x,y,n,col,r=13): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
ST={
 1:("Put the 2 long blue beams on the gray baseplate. Leave 2 empty rows of studs between them. The beams stick out 2 studs past each end of the plate.",[("FRONT of the car",.70,.02,"front",GRN)]),
 2:("Add 3 red bricks between the beams. Leave 3 empty studs at the FRONT, then a brick, 5 empty studs, a brick, 5 empty studs, and the last brick at the very BACK.",[("3 empty",.74,.02,"a",GREY),("5 empty",.40,.02,"b",GREY),("5 empty",.02,.16,"c",GREY)]),
 3:("Press on the battery. The USB hole goes at the FRONT. The side marked + goes on this side. That is the car's RIGHT side.",[("USB hole = FRONT",.70,.02,"usb",GRN),("+ side = RIGHT",.06,.06,"plus",RED)]),
 4:("Turn the car to see its BACK, RIGHT corner. Slide a yellow bushing onto the motor's rod, then press on the motor. The rod sticks out on the RIGHT. The gold studs go on the LEFT.",[("Rod on the RIGHT",.74,.08,"shaft",RED),("Gold studs",.02,.88,"gold",GOLD),("Bushing",.80,.36,"bush",BLUE)]),
 5:("Fill the trunk with 3 big red bricks. They go across both beams.",[]),
 6:("Add 2 red beams on top, one along each side.",[]),
 7:("Take the car off the baseplate. Push the 3 axles through both beams. Count the holes from the FRONT: use holes 1, 7 and 13.",[("Hole 1",.80,.02,"a",BLUE),("Hole 7",.42,.02,"b",BLUE),("Hole 13",.02,.10,"c",BLUE)]),
 8:("Push a wheel onto each end of every axle. Leave a tiny gap so they spin easily. Give the car a push. Does it roll?",[]),
 9:("Unplug the charger first! Look from the BACK. At the FRONT, add a green brick, then the lime NPN transistor.\nThe words EMITTER and BASE face you. EMITTER is on the LEFT.",[("EMITTER on the left",.02,.66,"em",INK),("BASE on the right",.76,.10,"base",INK)]),
 10:("Add a green brick, a big red brick, a long BLACK wire on the LEFT, and a slide switch on the RIGHT. This is the LIGHT switch.",[("Light switch",.0,.06,"sw",BLUE),("Black wire 1x4",.68,.90,"bw",INK)]),
 11:("Put a BLACK 1x3 wire on the LEFT and the 47K resistor on the RIGHT. A small red brick goes between their front ends.",[("47K resistor",.0,.06,"r",RED),("Black wire 1x3",.70,.90,"bw",INK)]),
 12:("Add the 2 headlights. The + on both lights goes at the very FRONT. Fill the middle with 2 red bricks.",[("+ at the front",.30,.0,"rp",RED),("+ at the front",.72,.92,"lp",RED)]),
 13:("Put 2 long wires across the car. The RED one goes at the very front. The BLACK one goes right behind it.",[("Red wire",.70,.02,"red",RED),("Black wire",.66,.92,"black",INK)]),
 14:("Behind the black wire, add the PHOTO SENSOR. This is the car's light-spotting eye. Then add a small RED wire on the RIGHT.",[("Photo sensor",.60,.92,"sensor",BLUE),("Red wire 1x2",.0,.06,"red",RED)]),
 15:("Add a long RED wire on top, on the RIGHT side. It brings power to the headlights.",[("Red wire 1x4",.0,.06,"red",RED)]),
 16:("In a bright room, slide the light switch on. Now cover the photo sensor with your hand. Do the headlights shine? Move your hand away. Do they turn off?\nIf not, slide the switch the other way and try again. Then see pages 19 and 20.",[("Cover me!",.70,.90,"sensor",BLUE),("Light switch",.0,.02,"sw",BLUE)]),
 17:("Turn the light switch off. Look from the BACK. Add the REMOTE block. Its + marks go on the RIGHT, and its tall black eye sits near the motor. Add a big red brick and a small red brick in front of it.",[("Remote's eye",.02,.86,"eye",BLUE),("+ marks this side",.62,.10,"plus",RED)]),
 18:("Put the second slide switch across the motor. This is the ENGINE switch.",[("Engine switch",.02,.86,"sw",BLUE)]),
 19:("Add the purple SIREN block. Its + and \u2013 side faces the engine switch, with + on the RIGHT. Behind it goes the SPEAKER. The speaker's 2 gold studs go next to the siren.",[("Siren: + on the RIGHT",.70,.10,"plus",RED),("Speaker's gold stud",.36,.0,"spk",GOLD)]),
 20:("Join the siren to the speaker with 2 small BLACK wires.",[("Small black wires",.60,.04,"a",INK),("",0,0,"b",INK)]),
 21:("RIGHT side: add the green block to the remote block. Its GOLD stud goes next to the engine switch. Then add a small RED wire, from the switch to the siren.\nLEFT side: add a BLACK 1x3 wire.",[("Red wire 1x2",.40,.0,"red",RED),("Green block: GOLD stud here",.76,.08,"gold",GRN),("Black wire 1x3",.02,.86,"black",INK)]),
 22:("LEFT side: stack another BLACK 1x3 wire on the first one. RIGHT side: add a small RED wire. It joins the green block's GOLD stud to the red wire.\nPut the color changing light across the top, above the remote's eye. Its + goes on the RIGHT.",[("+ on the RIGHT",.36,.97,"plus",RED),("Black wire 1x3",.02,.86,"black",INK),("Red wire 1x2",.62,.02,"red",RED)]),
 23:("Point the remote at the car and press any button. Do the siren and the police light start? Press again. Do they stop?\nIf the yellow bushing spins, slide the ENGINE switch the other way. It should be OFF for this test.",[("Police light",.06,.90,"roof",BLUE),("Speaker",.02,.12,"spk",BLUE)]),
 24:("The ENGINE switch is behind the police light. Slide it on. Press a button on the remote. Does the bushing spin? From this side, it should turn the same way as clock hands. Press again to stop.\nIf it turns the wrong way, see page 19.",[("Engine switch",.02,.92,"sw",BLUE)]),
 25:("Turn both switches off. Add 2 red bricks behind the sensor and 1 more on top. That wall hides the police light from the sensor. Add 3 blue plates in a stack, the clear windshield and your yellow driver. Keep the studs next to the driver empty so the remote's eye can see out.",[("Wall",.10,.92,"wall",RED),("Windshield",.32,.92,"glass",BLUE),("Driver",.62,.02,"driver",GOLD),("3 blue plates",.0,.62,"blue",BLUE)]),
 26:("Hook the rubber band around the FRONT wheel, under the MIDDLE wheel, and over the yellow bushing. It sits in the grooves. The back wheel has no band. Slide the bushing so the band runs straight.",[("1",.85,.0,"front",GRN),("2",.53,.0,"mid",GRN),("3",.33,.0,"shaft",GRN)]),
}
TEST={16:"TEST 1: HEADLIGHTS",23:"TEST 2: SIREN",24:"TEST 3: ENGINE"}
GLOW={16:("l","r"),23:("roof",),24:()}
def clock(cx,cy,r):
    c.setStrokeColor(GRN); c.setLineWidth(3.5); c.arc(cx-r,cy-r,cx+r,cy+r,-20,240); a=math.radians(-20); x,y=cx+r*math.cos(a),cy+r*math.sin(a)
    c.setFillColor(GRN); p=c.beginPath(); p.moveTo(x+7,y+3); p.lineTo(x-7,y+2); p.lineTo(x-1,y-10); p.close(); c.drawPath(p,fill=1,stroke=0)
def step(n,x):
    w=(W-28)/2; ix=x+16; iw=w-32
    if n in TEST: box(x+8,40,w-16,H-28-34,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",46); c.drawString(ix,H-72,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",46)
    partsbox(n,ix+nw+14,H-26,iw-nw-14)
    if n in TEST: head(TEST[n],ix+nw+14,H-62,19,GRN)
    t,calls=ST[n]; size=12.5; lines=wrap(t,"B",size,iw); base=50+(len(lines)-1)*size*1.3; text(t,ix,base,iw,size,"B",INK,1.3)
    py=base+24; ph=H-118-py; pj=draw(f"s{n:02d}",ix+4,py+8,iw-8,ph-10,GLOW.get(n,())); pt=meta[f"s{n:02d}"]["pts"]
    if n==24:
        gx,gy=ix+iw-54,py+44; q=pj(pt["shaft"]); c.setStrokeColor(GRN); c.setLineWidth(2); c.line(gx-20,gy+26,q[0],q[1]); c.setFillColor(GRN); c.circle(q[0],q[1],3.6,fill=1,stroke=0)
        c.setFillColor(white); c.setStrokeColor(GRN); c.setLineWidth(1.5); c.circle(gx,gy,33,fill=1,stroke=1); clock(gx,gy-1,22)
        c.setFillColor(HexColor("#5A5E62")); c.rect(gx-8,gy-3,16,6,fill=1,stroke=0); c.rect(gx-3,gy-8,6,16,fill=1,stroke=0); c.setFillColor(GRN); c.setFont("F",12); c.drawCentredString(gx-4,gy-48,"Spins this way")
    for i,(lab,fx,fy,k,col) in enumerate(calls):
        if not lab: continue                           # drawn with the label before it
        ls=wrap(lab,"B",10.5,80); ww=max(pdfmetrics.stringWidth(l,"B",10.5) for l in ls)+14; bx=min(ix+fx*iw,ix+iw-ww); by=py+fy*(ph-24)
        if i+1<len(calls) and not calls[i+1][0]:       # one label, two lines
            tx,ty=pj(pt[calls[i+1][3]]); c.setStrokeColor(col); c.setLineWidth(2); c.line(bx+ww/2,by+10,tx,ty); c.setFillColor(col); c.setStrokeColor(white); c.setLineWidth(.8); c.circle(tx,ty,3.6,fill=1,stroke=1)
        callout(lab,bx,by,pj(pt[k]),col)
# 1 cover
page[0]+=1; c.setFillColor(NAVY); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#FFE9A8")); c.circle(W-96,H-150,34,fill=1,stroke=0); c.setFillColor(NAVY); c.circle(W-82,H-140,31,fill=1,stroke=0)
c.setFillColor(HexColor("#FFF6D0")); [c.circle(x,y,r,fill=1,stroke=0) for x,y,r in ((60,560,2),(120,470,1.6),(640,480,1.8),(700,560,1.4),(90,390,1.8),(730,400,1.8),(330,478,1.6))]
c.setFillColor(HexColor("#24406F")); [c.rect(x,190,w,h,fill=1,stroke=0) for x,w,h in ((0,70,120),(80,60,170),(150,90,95),(560,80,110),(650,60,180),(720,80,130))]
c.setFillColor(HexColor("#FFD866")); [c.rect(x,y,9,12,fill=1,stroke=0) for x,y in ((16,270),(42,240),(94,320),(116,290),(94,250),(664,330),(688,300),(664,260),(738,280),(764,250),(584,262))]
c.setFillColor(HexColor("#59606B")); c.rect(0,38,W,152,fill=1,stroke=0); c.setFillColor(white); [c.rect(i*92-10,106,48,8,fill=1,stroke=0) for i in range(10)]
c.setFillColor(white); c.setFont("F",66); c.drawCentredString(W/2,H-84,"POLICE CAR"); c.setFillColor(HexColor("#FFD866")); c.setFont("F",20); c.drawCentredString(W/2,H-114,"Siren! Flashing light! Headlights that turn on in the dark!")
draw("cover",140,54,W-290,H-200,("l","r")); remote(W-104,200,1.15); c.setFillColor(white); c.setFont("B",13); c.drawCentredString(W/2,16,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 grown-ups
frame("For the grown-up helper"); y=H-86; cw=(W-2*M-30)/2; x2=M+4+cw+26
head("What this car does",M+4,y)
yy=bullets(["Press any button on the remote: the car drives forward, the siren sounds and the color changing light runs. Press again: all three stop.","With the light switch on, the headlights turn on by themselves in the dark, even when the car is parked.","The engine switch turns off only the motor. Use it to play with the siren and light on a table.","The remote block can only switch on and off, so the car cannot steer or reverse."],M+4,y-24,cw,12.5,6)
head("Good to know before you start",M+4,yy-8)
bullets(["This is a new design. Its fit, wiring and part counts were checked on a computer, but nobody has built a real one yet. Please do the three tests, at steps 16, 23 and 24.","The kits don't say how dark it must be for the sensor to switch. Page 19 shows how to adjust it.","The motor and siren share the battery. The siren may wobble or dip when the motor starts.","It uses the battery, remote, motor and both switches, so take your other builds apart first.","Charge the battery first, then unplug the charger."],M+4,yy-32,cw,12.5,6)
box(x2-10,52,cw+10,H-116,HexColor("#FFF0EE"),RED,12,2); head("Safety",x2+4,y-10,16,RED)
bullets(["The remote has a coin battery inside. Swallowing one can badly hurt a child in two hours. Keep its cover closed tight. If one is swallowed, get emergency help right away.","Keep the charger unplugged while you build. A transistor put in backward can get hot and be ruined if the battery is charging.","The siren is loud. Keep the speaker away from ears. Page 19 has a quiet mode.","Gold studs carry electricity. Never lay metal, such as coins, keys or foil, across them.","Never join the battery's + side straight to its \u2013 side with wire blocks.","If any block feels hot, turn both switches off, unplug the charger and take the blocks off the battery.","Keep hair, fingers and sleeves away from the wheels and the rubber band.","Drive on the floor, away from stairs, water and pets. Small parts are not for children under 3."],x2+4,y-38,cw-18,12.6,7.5,RED); end()
# 3 parts
frame("Find these parts"); cnt=collections.Counter(p["inv"] for p in PARTS); cols=8; cwid=(W-2*M)/cols; rh=114
NOTE={"Black axle, 6 long":"48 mm long","NPN transistor":"it must say NPN","47K resistor 1x3":"it must say 47K","Rainbow light 1x4":"color changing","Stud-to-wire block":"green, 1 gold stud"}
items=[(k,cnt[k]) for k in ORDER]+[("Remote control",1)]; assert len(items)<=32
for i,(k,n) in enumerate(items):
    x=M+(i%cols)*cwid; y=H-72-(i//cols+1)*rh+4; box(x+3,y,cwid-6,rh-7,PALE,None)
    if k=="Remote control": remote(x+cwid/2-13,y+34,.56)
    else: icon(k,x+(cwid-64)/2,y+34,64)
    c.setFillColor(RED); c.setFont("F",16); c.drawString(x+9,y+rh-25,f"{n}x"); note=NOTE.get(k); fs=8.8; ls=wrap(k,"B",fs,cwid-12); yy=y+(22 if (note or len(ls)>1) else 14); c.setFillColor(INK); c.setFont("B",fs)
    for l in ls: c.drawCentredString(x+cwid/2,yy,l); yy-=10.5
    if note: c.setFont("R",8.4); c.setFillColor(GREY); c.drawCentredString(x+cwid/2,yy,note)
end()
# 4 how to
frame("Before you build"); y=H-92; head("Know your car's sides",M+4,y,17); pj=draw("sides",M,120,380,340); pt=meta["sides"]["pts"]
callout("FRONT",M+306,128,pj(pt["front"]),GRN,13); callout("RIGHT side: battery says +",M+4,128,pj(pt["right"]),RED,12,130); callout("BACK",M+4,424,pj(pt["back"]),BLUE,13)
text("LEFT and RIGHT mean the driver's left and right. The driver looks out of the FRONT.",M+6,86,360,13,"B")
x=440; head("Four builder rules",x,y,17); y-=36
for n,(h,t) in enumerate([("Blue glow = new part","Every new part has a blue line around it."),("Gold studs are magic","Gold studs carry electricity. Put them in just the right spots."),("Match the + and \u2013","The lights, siren, remote block and transistor only work the right way around."),("Press down hard","Loose blocks are the number one reason things don't work.")],1):
    c.setFillColor(SUN); c.circle(x+18,y-8,18,fill=1,stroke=0); c.setFillColor(INK); c.setFont("F",19); c.drawCentredString(x+18,y-15,str(n)); head(h,x+48,y,15); text(t,x+48,y-19,262,13); y-=84
end()
# 5-17 steps
for a in range(1,27,2):
    frame(); step(a,14); c.setStrokeColor(SUN); c.setLineWidth(3); c.line(W/2,44,W/2,H-30); step(a+1,W/2); end()
# 18 drive
frame("Officer, start your engine!"); draw("drive",M+66,150,385,330,("roof",)); remote(M+10,330,1.25); x=492; y=H-96
for n,(h,t) in enumerate([("Put the car on the floor","Pick a hard, flat floor with a long, clear space."),("Light switch on","The headlights now wait for the dark."),("Engine switch on","If the car zooms off right away, press the remote once."),("GO!","Stand up, point the remote down at the front of the car, and press any button."),("STOP!","Press any button again."),("All done?","Turn off both switches. The remote block still sips a little power, so charge the battery before the next drive.")],1):
    num(x,y-5,n,GRN if n<5 else RED,17); head(h,x+44,y,15); y=min(text(t,x+44,y-18,226,12.5)-15,y-56)
box(M+4,50,436,88,CREAM,SUN); head("Mission: the dark tunnel",M+18,116,14); text("Make a tunnel from a big box or a blanket over two chairs. Drive the car in. Do the headlights come on? Do they go off when it drives out?",M+18,97,408,12.5); end()
# 19 adjust
frame("Make it just right"); lw=372; y=H-88
head("Set the light sensor",M+4,y,17); y=text("The 47K resistor picks how dark it must be. To swap it, lift off the blue plates, the long red wire on top, the small red wire and the photo sensor. Change the resistor. Then put them back.",M+4,y-22,lw,12.5)-10
for a,b,k in (("The headlights stay off in a dark room","Use the 10K resistor 1x3","10K"),("The headlights are on in a bright room","Use the 100K resistor 1x3","100K")):
    box(M+4,y-46,lw,54,PALE,None,8); text(a,M+14,y-9,165,12.5,"B",BLUE); c.setFillColor(HexColor("#8E2A28")); c.roundRect(M+194,y-29,52,20,3,fill=1,stroke=0); c.setFillColor(white); c.setFont("B",12); c.drawCentredString(M+220,y-23,k); text(b,M+256,y-14,116,12.5); y-=62
text("Shiny lamps, sunny windows and shadows all change the light. Test the car where you will play.",M+4,y,lw,12.5)
draw("s14",M+20,46,lw-40,y-70)
x=M+lw+36; rw=W-M-x-4; y=H-88; c.setStrokeColor(SUN); c.setLineWidth(3); c.line(x-18,44,x-18,H-66)
head("Quiet mode",x,y,17); y=text("Too loud? Lift off one of the 2 small black wires next to the speaker. The car still drives and flashes. Put the wire back for the siren.",x,y-22,rw,12.5)-6
pj=draw("s20",x+6,y-150,rw-90,150); callout("Lift one off",x+rw-84,y-120,pj(meta["s20"]["pts"]["a"]),INK); y-=172
head("Drives backward?",x,y,17); y=text("Unhook the band from the yellow bushing. Twist the band half a turn so it makes a number 8. Hook it back on the bushing. Now the wheels turn the other way.",x,y-22,rw,12.5)-6
def belt(cx,cy,cross):
    R,r,d=26,9,88; c.setStrokeColor(HexColor("#D9A800")); c.setLineWidth(4); s_=(R+r)/d if cross else (R-r)/d; a=math.acos(s_)
    for q in (1,-1):
        p1=(cx+R*math.cos(a),cy+q*R*math.sin(a)); p2=(cx+d-r*math.cos(a),cy-q*r*math.sin(a)) if cross else (cx+d+r*math.cos(a),cy+q*r*math.sin(a)); c.line(*p1,*p2)
    A=math.degrees(a); c.arc(cx-R,cy-R,cx+R,cy+R,A,360-2*A); B=180-A if cross else A
    (c.arc(cx+d-r,cy-r,cx+d+r,cy+r,-B,2*B)); c.setFillColor(HexColor("#F28A1A")); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(cx,cy,R-4,fill=1,stroke=1); c.setFillColor(HexColor("#F5DE1E")); c.circle(cx+d,cy,r-3,fill=1,stroke=1)
yc=y-36; belt(x+34,yc,False); belt(x+34+rw/2,yc,True); c.setFillColor(INK); c.setFont("B",11); c.drawCentredString(x+72,yc-46,"Normal"); c.drawCentredString(x+72+rw/2,yc-46,"With a twist"); end()
# 20 trouble
frame("Fix-it page"); rows=[("Nothing works","Charge the battery, then unplug the charger. Press every block down hard. The battery can fall asleep. Turn the light switch off and on to wake it up."),
 ("The headlights never come on","Is the light switch on? Cover the sensor all the way. Check step 9: EMITTER on the left, looking from the back. Check that the transistor says NPN, not PNP. Then try page 19."),
 ("One headlight is dark","Turn that light around so its + is at the very front. Press it down hard."),
 ("The headlights flicker","The sensor may see the flashing police light. Check the little red wall behind the sensor from step 25."),
 ("The remote does nothing","Pull out the remote's plastic tab. Stand in front of the car, point the remote down at it, and move closer. Check that the remote block's + marks are on the RIGHT. Still hard to reach? Take off the top brick of the little red wall."),
 ("Police light works, but no siren","Check the 2 small black wires. Check that the siren's + is on the RIGHT, next to the engine switch. Check that the speaker's gold studs are next to the siren."),
 ("The siren sounds strange","A little wobble is normal when the motor runs. If it gets worse, charge the battery."),
 ("The bushing spins but the car sits still","Push the bushing and wheels on tight. Check that the band sits in the grooves. If a wheel rubs, pull it out a tiny bit."),
 ("Siren but no motor","Is the engine switch on? Check step 4: the motor's rod goes on the RIGHT."),
 ("The motor hums but won't turn","Press the remote to stop, then turn the engine switch off. Something is stuck. Take off the band and see if the wheels roll freely.")]
y=H-82
for i,(a,b) in enumerate(rows):
    ls=wrap(b,"R",12.8,W-2*M-254); la=wrap(a,"B",12.8,212); h=max(max(len(ls),len(la))*16.4+15,38)
    if i%2==0: box(M,y-h+12,W-2*M,h,PALE,None,6)
    text(a,M+12,y-5,212,12.8,"B",BLUE); text(b,M+240,y-5,W-2*M-254,12.8); y-=h+2
assert y>20,y
end()
# 21 circuit
frame("How the electricity flows")
def node(x,y,w,h,t,col,fg=white,sub=None):
    box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",11.4); c.drawCentredString(x+w/2,y+h/2+(3 if sub else -5),t)
    if sub: c.setFont("B",9.5); c.drawCentredString(x+w/2,y+h/2-12,sub)
def wire(pts,col,arrow=True):
    c.setStrokeColor(col); c.setLineWidth(4); c.setLineJoin(1); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1)
    if not arrow: return
    (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-11*ux+6*uy,y1-11*uy-6*ux); p.lineTo(x1-11*ux-6*uy,y1-11*uy+6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
node(44,250,100,190,"BATTERY","#F5DE1E",INK)
wire([(144,420),(178,420)],RED); node(178,398,118,44,"LIGHT SWITCH","#41454F"); wire([(296,420),(330,420)],RED); node(330,398,118,44,"HEADLIGHTS","#E9D98A",INK); wire([(448,420),(482,420)],INK); node(482,398,118,44,"TRANSISTOR","#C3E01F",INK,"a tiny gate")
node(622,452,112,44,"PHOTO SENSOR","#8E2A28",white,"works the gate"); c.setDash(4,4); wire([(678,452),(678,420),(600,420)],GRN); c.setDash()
wire([(541,442),(541,508),(94,508),(94,440)],INK)
wire([(144,300),(178,300)],RED); node(178,278,118,44,"REMOTE BLOCK","#41454F",white,"needs a press")
wire([(296,300),(316,300)],RED,False); wire([(316,300),(316,354),(350,354)],RED); wire([(316,300),(350,300)],RED); wire([(316,300),(316,246),(350,246)],RED)
node(350,334,150,40,"POLICE LIGHT","#5B8DEF"); node(350,280,150,40,"SIREN + SPEAKER","#6E2C9C"); node(350,226,150,40,"ENGINE SWITCH","#41454F"); wire([(500,246),(530,246)],RED); node(530,226,128,40,"MOTOR","#F47B12",INK)
wire([(500,354),(700,354)],INK,False); wire([(500,300),(700,300)],INK,False); wire([(658,246),(700,246)],INK,False); wire([(700,354),(700,204),(94,204),(94,250)],INK)
c.setFont("B",11); c.setFillColor(RED); c.drawString(148,427,"+"); c.drawString(148,307,"+"); c.setFillColor(INK); c.drawString(290,514,"back to \u2013"); c.drawString(290,190,"back to \u2013")
y=text("Electricity leaves the battery's + side, does a job, and comes back to the \u2013 side. A path with no gaps is called a circuit. This car has two: one for the headlights and one for everything the remote starts.",M+10,166,W-2*M-20,12.8,"B")-5
text("How do the headlights know it's dark? The transistor is like a gate. A little electricity through the 47K resistor pushes the gate open. In bright light, the photo sensor lets that little push slip away, so the gate stays shut. In the dark, the sensor blocks the way out. The push opens the gate, and the headlights shine!",M+10,y,W-2*M-20,12.8); end()
c.save(); print("pages",page[0],"bytes",os.path.getsize(OUT))
