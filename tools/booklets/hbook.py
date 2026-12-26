"""Builds the rescue helicopter booklet. Page layout helpers come from the top half of book.py."""
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"book.py"),encoding="utf-8").read().split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from heli import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"hshots")'),("Spark Racer: a remote control car","Rescue Helicopter: two spinning rotors and flashing lights")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
exec(src)
GOLD=HexColor("#9A6B00"); SKY=HexColor("#4FB3EE"); PAD=HexColor("#59606B")
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def num(x,y,n,col,r=13): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
def arrow(x0,y0,x1,y1,col,lw=5,h=13):
    d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setStrokeColor(col); c.setLineWidth(lw); c.line(x0,y0,x1-ux*h*.8,y1-uy*h*.8); c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-h*ux+h*.6*uy,y1-h*uy-h*.6*ux); p.lineTo(x1-h*ux-h*.6*uy,y1-h*uy+h*.6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
ST={
 1:("Make 2 landing skids. Put 2 red bricks on each long yellow beam. Leave 2 empty studs at each end, and 4 empty studs in the middle.",[]),
 2:("Join the skids with 2 yellow plates. Put one plate on each pair of red bricks.",[]),
 3:("Press the battery on top. The USB hole goes at the TAIL. The side marked + goes on the LEFT.\nThe 2 gold studs are now at the front.",[("USB hole = TAIL",.70,.06,"usb",GRN),("+ side = LEFT",.02,.02,"plus",RED),("Gold studs in front",.0,.92,"g1",GOLD)]),
 4:("Now build the nose on the table. Put the WHITE light in front of a big red brick. Turn the light so its + is on this corner.",[("+ goes here",.24,.0,"plus",RED)]),
 5:("Press 3 parts on top: a slide switch on the LEFT, a big red brick in the middle, and a long BLACK wire on the RIGHT. They stick out at the back.",[("Light switch",.70,.02,"sw",BLUE),("Black wire",.0,.92,"bw",INK)]),
 6:("Press the nose onto the front of the battery. The part that sticks out goes over the battery's 2 gold studs. Push down hard!",[("Over the gold stud",.02,.90,"gold",GOLD)]),
 7:("Press on the 2 long blue beams, side by side, right behind the nose. This is the tail boom. Look under it: you can still reach the USB hole.",[("Tail boom",.36,.92,"beam",BLUE)]),
 8:("On each side, right behind the nose, add a small red brick. Then add a long wire.\nThe RED wire goes on the LEFT. The BLACK wire goes on the RIGHT.",[("Red wire on the LEFT",.72,.02,"red",RED),("Black wire on the RIGHT",.02,.92,"black",INK)]),
 9:("Put the RAINBOW light on the nose. Its + goes on the LEFT, just like the white light.",[("+ on the LEFT",.04,.0,"plus",RED)]),
 10:("Slide the switch on the nose. Do both lights shine? Now turn them off.\nIf a light stays dark, turn it around so its + is on the LEFT, and press it down hard.",[("Slide me!",.66,.02,"sw",BLUE)]),
 11:("Add the ENGINE switch on the LEFT and a long BLACK wire on the RIGHT. Make sure the engine switch is OFF.",[("Engine switch",.66,.02,"sw",BLUE),("Black wire",.02,.92,"bw",INK)]),
 12:("Put a big red brick in the middle and a small red brick on each side. Then add 2 green blocks. Their gold studs go toward the NOSE. Their holes point to the TAIL. They wiggle until the next step.",[("Gold stud",.74,.02,"g1",GOLD),("Gold stud",.04,.92,"g2",GOLD)]),
 13:("Press on the BIG motor. Its 2 gold studs go toward the NOSE. The rod points up to the sky.",[("Gold studs toward the nose",.72,.02,"gold",GOLD),("Rod",.86,.90,"rod",RED)]),
 14:("Slide the engine switch on. Does the rod spin? Now turn it off.\nIf it does not spin, slide the switch the other way. Then press every block down hard.",[("Engine switch",.66,.02,"sw",BLUE),("Rod",.86,.90,"rod",RED)]),
 15:("Turn the helicopter to see its TAIL. Add 2 yellow curved slopes. Right behind them, add the small motor. Its rod sticks out on the LEFT. Its 2 tiny holes face the NOSE.",[("Rod on the LEFT",.50,.0,"rod",RED),("Curved slopes",.62,.94,"curve",BLUE)]),
 16:("Build the tail fin. Stack 4 small red bricks behind the motor. Put 2 blue slopes on top. The slopes hold on to the motor too.",[("Tail fin",.72,.94,"fin",BLUE)]),
 17:("Both switches OFF! Push a jumper wire into each green block. Push the other ends into the 2 holes in the small motor. Either hole is fine. Any color is fine. Bend the wires down, away from the top rotor.",[("Red jumper",.72,.16,"red",RED),("Black jumper",.10,.76,"black",INK),("2 holes",.44,.94,"plug",BLUE)]),
 18:("Push an orange wheel onto the small motor's rod. This is the tail rotor! Leave a tiny gap so it doesn't rub.",[("Tail rotor",.72,.0,"wheel",BLUE)]),
 19:("Slide the engine switch on. Do the big rod AND the orange wheel spin? Now turn it off.\nIf the wheel sits still, push all 4 wire ends in again.",[("Tail rotor",.72,.0,"wheel",BLUE),("Engine switch",.0,.94,"sw",BLUE)]),
 20:("Time for the crew! Add the clear windshield, then your 2 yellow crew members behind it.",[("Windshield",.0,.52,"glass",BLUE),("Pilot",.02,.74,"pilot",GOLD),("Helper",.10,.92,"co",GOLD)]),
 21:("Build the top rotor in your hands. Push the PLUS-shaped end of the blue pin into the gray connector. Push the ROUND end into the gray fan blade until it clicks.",[]),
 22:("Engine switch OFF! Push the gray connector down onto the big motor's rod. It should stand up straight.",[("Push down here",.02,.92,"rod",RED)]),
 23:("Put the helicopter on the table and hold the battery sides. Keep your face and hair away from the blades. Turn on the lights. Turn on the engine. LIFTOFF!",[("Engine switch",.70,.12,"sw",BLUE),("Light switch",.62,.0,"sw2",BLUE)]),
}
TEST={10:"TEST 1: LIGHTS",14:"TEST 2: BIG MOTOR",19:"TEST 3: TAIL ROTOR",23:"TEST 4: LIFTOFF!"}
GLOW={10:("w",),23:("w",)}
def step(n,x):
    w=(W-28)/2; ix=x+16; iw=w-32
    if n in TEST: box(x+8,40,w-16,H-28-34,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",46); c.drawString(ix,H-72,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",46)
    partsbox(n,ix+nw+14,H-26,iw-nw-14)
    if n in TEST: head(TEST[n],ix+nw+14,H-62,19,GRN)
    if n==22: draw("rotor",ix+nw+14,H-104,84,78); head("your rotor",ix+nw+104,H-70,14,BLUE)
    if n==6: draw("s05",ix+nw+14,H-104,84,78); head("your nose",ix+nw+104,H-70,14,BLUE)
    t,calls=ST[n]; size=12.5; lines=wrap(t,"B",size,iw); base=50+(len(lines)-1)*size*1.3; text(t,ix,base,iw,size,"B",INK,1.3)
    py=base+24; ph=H-118-py; pj=draw(f"s{n:02d}",ix+4,py+8,iw-8,ph-10,GLOW.get(n,())); pt=meta[f"s{n:02d}"]["pts"]
    if n==21:
        for lab,yy in (("Fan blade",.97),("Round end up",.45),("Plus end down",.36),("Gray connector",.12)): c.setFillColor(BLUE); c.setFont("B",12); c.drawString(ix+iw*.62,py+ph*yy,lab)
    for lab,fx,fy,k,col in calls:
        ls=wrap(lab,"B",10.5,80); ww=max(pdfmetrics.stringWidth(l,"B",10.5) for l in ls)+14
        callout(lab,min(ix+fx*iw,ix+iw-ww),py+fy*(ph-24),pj(pt[k]),col)
def cloud(x,y,s):
    c.setFillColor(white)
    for dx,dy,r in ((0,0,18),(22,8,24),(48,2,19),(24,-6,18)): c.circle(x+dx*s,y+dy*s,r*s,fill=1,stroke=0)
# 1 cover
page[0]+=1; c.setFillColor(SKY); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#FFD84A")); c.circle(74,H-150,34,fill=1,stroke=0)
[cloud(*q) for q in ((130,400,1.1),(640,430,1.2),(38,250,.8),(700,250,.9))]
c.setFillColor(HexColor("#6E8FA8")); p=c.beginPath(); p.moveTo(0,120); [p.lineTo(*q) for q in ((90,235),(170,150),(280,250),(380,140),(500,240),(610,150),(700,225),(W,140),(W,60),(0,60))]; p.close(); c.drawPath(p,fill=1,stroke=0)
c.setFillColor(HexColor("#5FB04A")); c.rect(0,0,W,112,fill=1,stroke=0); c.setFillColor(PAD); c.ellipse(120,34,W-120,150,fill=1,stroke=0); c.setStrokeColor(SUN); c.setLineWidth(5); c.ellipse(138,42,W-138,142,fill=0,stroke=1)
c.setFillColor(white); c.setFont("F",56); c.drawCentredString(W/2,H-76,"RESCUE HELICOPTER"); c.setFillColor(INK); c.setFont("F",20); c.drawCentredString(W/2,H-106,"Two spinning rotors! Rainbow light! Ready for a mission!")
draw("cover",136,66,W-272,H-186,("w",)); c.setFillColor(white); c.setFont("B",13); c.drawCentredString(W/2,15,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 grown-ups
frame("For the grown-up helper"); y=H-86; cw=(W-2*M-30)/2; x2=M+4+cw+26
head("What this helicopter does",M+4,y)
yy=bullets(["The engine switch spins the top rotor and the tail rotor together.","The light switch on the nose turns on a white landing light and a rainbow light.","It does not lift off by itself. Your pilot holds it by the battery sides or the skids and flies it around the room."],M+4,y-24,cw,13,6)
head("Good to know before you start",M+4,yy-10)
bullets(["This is a new design. Its fit, wiring, balance and part counts were checked on a computer, but nobody has built a real one yet. Please do the 4 tests, at steps 10, 14, 19 and 23.","The top rotor goes together the same way as in the Intro Kit's own small helicopter. Running both motors from one switch is new.","It needs the battery, both slide switches and 2 jumper wires. Take your other builds apart first.","Peel the jumper wires apart gently. Pick 2 long ones with pins at both ends.","Charge the battery first. Then unplug the charger."],M+4,yy-35,cw,13,6)
box(x2-10,52,cw+10,H-116,HexColor("#FFF0EE"),RED,12,2); head("Safety",x2+4,y-10,16,RED)
bullets(["Keep faces, eyes, hair, strings and sleeves away from the blades. Never point the rotor at anyone.","Turn the engine OFF before you touch the rotor, the wires or the wheel.","Use only the gray fan blade on the big motor. It spins fast. Beams or other long parts could fly off and hurt someone.","Jumper wires have pointy metal ends. NEVER put them in a wall outlet.","Gold studs carry electricity. Keep coins, keys and foil away. Never join the battery's + side straight to its \u2013 side.","If any block feels hot, turn both switches off and take the blocks off the battery.","Turn both switches off before you charge it. Small parts are not for children under 3."],x2+4,y-40,cw-18,14,11,RED); end()
# 3 parts
frame("Find these parts"); cnt=collections.Counter(p["inv"] for p in PARTS); cols=6; cwid=(W-2*M)/cols; rh=113
NOTE={"Big motor":"it says R300 MOTOR","N20 motor":"the small motor","Rainbow light 1x4":"changes color","White light 1x4":"warm white","Stud-to-wire block":"green, 1 gold stud","Jumper wire":"any colors","Blue axle pin":"plus end and round end"}
items=[(k,cnt[k]) for k in ORDER]; assert len(items)<=24
for i,(k,n) in enumerate(items):
    x=M+(i%cols)*cwid; y=H-72-(i//cols+1)*rh+4; box(x+3,y,cwid-6,rh-7,PALE,None); icon(k,x+(cwid-66)/2+8,y+34,66); c.setFillColor(RED); c.setFont("F",16); c.drawString(x+10,y+rh-27,f"{n}x")
    note=NOTE.get(k); ls=wrap(k,"B",9.3,cwid-14); yy=y+(22 if note or len(ls)>1 else 14); c.setFillColor(INK); c.setFont("B",9.3)
    for l in ls: c.drawCentredString(x+cwid/2,yy,l); yy-=11
    if note: c.setFont("R",8.6); c.setFillColor(GREY); c.drawCentredString(x+cwid/2,y+9,note)
end()
# 4 before you build
frame("Before you build"); y=H-92; head("Know your helicopter's sides",M+4,y,17); pj=draw("sides",M,116,390,350); pt=meta["sides"]["pts"]
callout("NOSE",M+4,130,pj(pt["nose"]),GRN,13); callout("LEFT side: battery says +",M+250,126,pj(pt["left"]),RED,12,130); callout("TAIL",M+338,250,pj(pt["tail"]),BLUE,13); callout("RIGHT side",M+4,400,pj(pt["right"]),INK,13)
text("LEFT and RIGHT mean the pilot's left and right. The pilot looks out over the NOSE.",M+6,86,370,13,"B")
x=440; head("Four builder rules",x,y,17); y-=36
for n,(h,t) in enumerate([("Blue glow = new part","Every new part has a blue line around it."),("Gold studs are magic","Gold studs carry electricity. Put them in just the right spots."),("Match the +","On both lights, the + goes on the LEFT. The battery's + side is on the LEFT too."),("Press down hard","Loose blocks are the number one reason things don't work.")],1):
    c.setFillColor(SUN); c.circle(x+18,y-8,18,fill=1,stroke=0); c.setFillColor(INK); c.setFont("F",19); c.drawCentredString(x+18,y-15,str(n)); head(h,x+48,y,15); text(t,x+48,y-19,262,13); y-=84
end()
# 5-15 steps
def middle(): c.setStrokeColor(SUN); c.setLineWidth(3); c.line(W/2,44,W/2,H-30)
for a in range(1,22,2): frame(); step(a,14); middle(); step(a+1,W/2); end()
# 16 liftoff and flight rules
frame(); step(23,14); middle(); x=W/2+20; w=W-M-x; y=H-64; head("Pilot rules",x,y,24,BLUE); y-=42
for n,(h,t) in enumerate([("Hold it right","Hold the battery sides or the yellow skids. Keep your fingers off the blades."),("Look around","Fly away from faces, hair, pets and drinks."),("Engine off to land","Turn the engine off. Wait for the blades to stop."),("Engine off to fix","Is something loose? Turn the engine off before you touch it."),("All done?","Turn off both switches so the battery can rest.")],1):
    num(x,y-5,n,GRN if n<3 else RED,17); head(h,x+46,y,16); y=text(t,x+46,y-19,w-50,13.5)-22
end()
# 17 missions
frame("Choose your mission!"); draw("fly",M,120,350,360,("w",)); lx=M+4
box(lx,46,350,80,CREAM,SUN); head("Make it real",lx+14,104,14); text("Say it like a pilot: \u201cRescue One to base. We are ready for takeoff!\u201d Then land right on the H on page 20.",lx+14,85,324,12.5)
x=410; y=H-92
for n,(h,t) in enumerate([("Mountain rescue","Stack pillows to make a mountain. Put a toy on top. Fly up and find it."),("Night search","Turn the room lights down low. Use the landing light to look for a hidden toy."),("Perfect landing","Can you set both skids on the landing pad without a bump?"),("Island hop","Put 3 books on the floor. They are islands! Land on each one."),("Wind test","Hold a small piece of tissue NEXT to the helicopter, not near the blades. Does the wind move it?")],1):
    num(x,y-5,n,BLUE,17); head(h,x+46,y,16); y=text(t,x+46,y-19,W-M-x-52,13.5)-22
end()
# 18 fix-it
frame("Fix-it page"); rows=[("Nothing works","Charge the battery, then unplug the charger. Is the battery's + side on the LEFT and its USB hole at the TAIL? Press the nose down hard. The battery can fall asleep. Turn a switch off and on to wake it up."),
 ("One light is dark","Turn that light around so its + is on the LEFT. Press it down hard."),
 ("Lights work, but no motors","Is the engine switch on? Check the long black wire across from it, from step 11. Press the big motor down hard. Its gold studs go toward the nose."),
 ("Only the top rotor spins","Turn the engine off. Push all 4 jumper wire ends in again. Check that the green blocks' gold studs point to the nose. Try 2 other jumper wires."),
 ("The rod spins, but the blades are slow","The blades can slip a little on the blue pin. That is normal. Turn the engine off and push the pin in until it clicks."),
 ("The top rotor wobbles or rubs","Turn the engine off. Push the gray connector down straight. Bend the jumper wires down, away from the blades."),
 ("The tail rotor rubs","Turn the engine off. Pull the orange wheel out a tiny bit."),
 ("A motor hums but won't turn","Turn the engine off right away. Something is stuck. Find what is rubbing and move it before you try again."),
 ("The motors sound slow","The battery is getting low. Turn both switches off and charge it."),
 ("A skid fell off","Press the red bricks down hard onto the yellow beam. Lift the helicopter by the battery, not by one skid.")]
y=H-82
for i,(a,b) in enumerate(rows):
    ls=wrap(b,"R",12.8,W-2*M-254); la=wrap(a,"B",12.8,212); h=max(max(len(ls),len(la))*16.4+15,38)
    if i%2==0: box(M,y-h+12,W-2*M,h,PALE,None,6)
    text(a,M+12,y-5,212,12.8,"B",BLUE); text(b,M+240,y-5,W-2*M-254,12.8); y-=h+2
assert y>20,y
end()
# 19 how it works
frame("How it works")
def node(x,y,w,h,t,col,fg=white,sub=None):
    box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",12); c.drawCentredString(x+w/2,y+h/2+(3 if sub else -5),t)
    if sub: c.setFont("B",9.5); c.drawCentredString(x+w/2,y+h/2-12,sub)
def wire(pts,col,tip=True):
    c.setStrokeColor(col); c.setLineWidth(4); c.setLineJoin(1); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1)
    if tip: arrow(*pts[-2],*pts[-1],col,4,11)
node(44,262,100,196,"BATTERY","#F5DE1E",INK)
wire([(144,420),(180,420)],RED); node(180,398,124,44,"LIGHT SWITCH","#41454F"); wire([(304,420),(330,420)],RED,False); wire([(330,420),(330,442),(364,442)],RED); wire([(330,420),(330,396),(364,396)],RED)
node(364,424,160,36,"LANDING LIGHT","#E9D98A",INK); node(364,378,160,36,"RAINBOW LIGHT","#5B8DEF")
wire([(524,442),(560,442)],INK,False); wire([(524,396),(560,396)],INK,False); wire([(560,396),(560,484),(94,484),(94,458)],INK)
wire([(144,300),(180,300)],RED); node(180,278,124,44,"ENGINE SWITCH","#41454F"); wire([(304,300),(330,300)],RED,False); wire([(330,300),(330,324),(364,324)],RED); wire([(330,300),(330,278),(364,278)],RED)
node(364,306,160,36,"BIG MOTOR","#F47B12",INK); node(364,260,160,36,"SMALL MOTOR","#F47B12",INK)
wire([(524,324),(560,324)],INK,False); wire([(524,278),(560,278)],INK,False); wire([(560,324),(560,232),(94,232),(94,262)],INK)
c.setFont("B",11); c.setFillColor(RED); c.drawString(149,427,"+"); c.drawString(149,307,"+"); c.setFillColor(INK); c.drawString(300,490,"back to \u2013"); c.drawString(300,217,"back to \u2013")
box(586,232,166,258,CREAM,SUN); head("Two circuits",598,466,14); text("Each switch works its own loop. That is why the lights can shine while the rotors rest.",598,446,146,12.5); head("Red and black",598,352,14); text("On your helicopter, + power runs along the LEFT side and comes back along the RIGHT side.",598,332,146,12.5)
y=text("Electricity leaves the battery's + side, does a job, and comes back to the \u2013 side. A path with no gaps is called a circuit. A switch makes a gap. No path, no power!",M+10,194,W-2*M-20,13,"B")-8
text("Why do helicopters have a tail rotor? When the big rotor on top spins one way, it tries to twist the helicopter the other way. On a real helicopter, the tail rotor pushes sideways to stop the twist. Without it, the pilot would spin around and around like a merry-go-round!",M+10,y,W-2*M-20,13); end()
# 20 landing pad
page[0]+=1; c.setFillColor(PAD); c.rect(0,0,W,H,fill=1,stroke=0); c.setStrokeColor(SUN); c.setLineWidth(10); c.circle(W/2,H/2,262,fill=0,stroke=1); c.setStrokeColor(white); c.setLineWidth(4); c.circle(W/2,H/2,244,fill=0,stroke=1)
c.setFillColor(white); [c.rect(W/2+q*92-22,H/2-120,44,240,fill=1,stroke=0) for q in (-1,1)]; c.rect(W/2-92,H/2-22,184,44,fill=1,stroke=0)
for q in ((40,40),(W-40,40),(40,H-40),(W-40,H-40)): c.setFillColor(RED); c.circle(*q,15,fill=1,stroke=0); c.setFillColor(HexColor("#FFB3A8")); c.circle(*q,7,fill=1,stroke=0)
c.setFillColor(white); c.setFont("F",19); c.drawCentredString(W/2,H/2+158,"RESCUE BASE"); c.setFont("B",13); c.drawCentredString(W/2,H/2-172,"Print this page to make a landing pad")
c.setFont("B",10); c.drawRightString(W-26,14,str(page[0])); end()
c.save(); print("pages",page[0],"bytes",os.path.getsize(OUT))
