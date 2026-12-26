"""Builds the PDF booklet from the rendered pictures."""
import os, sys, json, collections, math
import numpy as np
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from car import PARTS
HERE=os.path.dirname(os.path.abspath(__file__)); SH=os.path.join(HERE,"shots"); OUT=sys.argv[1]
W,H=landscape(letter); M=30
import fonts
pdfmetrics.registerFont(TTFont("B",fonts.BOLD)); pdfmetrics.registerFont(TTFont("R",fonts.REGULAR)); pdfmetrics.registerFont(TTFont("F",fonts.HEAD))
BLUE=HexColor("#1478D4"); INK=HexColor("#1F2430"); SUN=HexColor("#FFC928"); PALE=HexColor("#EAF4FF"); RED=HexColor("#D01012"); GRN=HexColor("#1F7F33"); CREAM=HexColor("#FFF6DC"); GREY=HexColor("#5B6270")
meta=json.load(open(os.path.join(SH,"meta.json")))
c=canvas.Canvas(OUT,pagesize=(W,H)); c.setTitle("Spark Racer: a remote control car"); c.setSubject("SparkBlocks assembly booklet"); page=[0]
_im={}
def pic(name,glow=()):
    k=(name,tuple(glow))
    if k not in _im:
        im=Image.open(os.path.join(SH,name+".png")).convert("RGBA")
        if glow:
            a=np.array(im).astype(float); h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w]
            for g in glow:
                gx,gy=meta[name]["pts"][g]; d=np.hypot(X-gx,Y-gy)/(w*.085); s=np.clip(1-d,0,1)**1.3*.95
                al=a[...,3:4]/255; s3=s[...,None]; col=np.array([255,226,60.])
                a[...,:3]=np.where(al>0,a[...,:3]*(1-s3)+col*s3,col); a[...,3]=np.maximum(a[...,3],s*255)
            im=Image.fromarray(a.clip(0,255).astype(np.uint8),"RGBA")
        _im[k]=(ImageReader(im),im.size)
    return _im[k]
def draw(name,x,y,w,h,glow=()):
    """fit in the box; returns function px->page"""
    r,(iw,ih)=pic(name,glow); s=min(w/iw,h/ih); x0=x+(w-iw*s)/2; y0=y+(h-ih*s)/2
    c.drawImage(r,x0,y0,iw*s,ih*s,mask="auto"); return lambda p:(x0+p[0]*s,y0+(ih-p[1])*s)
def wrap(t,font,size,w):
    out=[]
    for para in t.split("\n"):
        line=""
        for word in para.split(" "):
            n=(line+" "+word).strip()
            if pdfmetrics.stringWidth(n,font,size)>w and line: out.append(line); line=word
            else: line=n
        out.append(line)
    return out
def text(t,x,y,w,size=13,font="R",color=INK,lead=1.28,center=False):
    c.setFillColor(color); c.setFont(font,size)
    for l in wrap(t,font,size,w):
        (c.drawCentredString(x+w/2,y,l) if center else c.drawString(x,y,l)); y-=size*lead
    return y
def box(x,y,w,h,fill=white,stroke=BLUE,r=9,lw=1.6):
    c.setLineWidth(lw); c.setFillColor(fill); c.setStrokeColor(stroke or fill); c.roundRect(x,y,w,h,r,fill=1,stroke=1 if stroke else 0)
def callout(t,bx,by,target,color=BLUE,size=10.5,w=92):
    ls=wrap(t,"B",size,w-12); h=len(ls)*size*1.2+9; ww=max(pdfmetrics.stringWidth(l,"B",size) for l in ls)+14
    cx,cy=bx+ww/2,by+h/2; tx,ty=target
    c.setStrokeColor(color); c.setLineWidth(2); c.line(cx,cy,tx,ty); c.setFillColor(color); c.setStrokeColor(white); c.setLineWidth(.8); c.circle(tx,ty,3.6,fill=1,stroke=1)
    box(bx,by,ww,h,color,white,6,1); c.setFillColor(white); c.setFont("B",size); y=by+h-size-2.5
    for l in ls: c.drawCentredString(cx,y,l); y-=size*1.2
def frame(title=None,bg=white):
    page[0]+=1; c.setFillColor(SUN); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(bg); c.roundRect(14,14,W-28,H-28,14,fill=1,stroke=0)
    c.setFillColor(GREY); c.setFont("B",10); c.drawRightString(W-26,21,str(page[0]))
    if title: c.setFillColor(BLUE); c.setFont("F",27); c.drawString(M+4,H-54,title)
def end(): c.showPage()
ORDER=[]
[ORDER.append(p["inv"]) for p in PARTS if p["inv"] not in ORDER]
def icon(inv,x,y,s): draw("i_"+inv.replace(" ","_").replace(",",""),x,y,s,s)
def partsbox(n,x,ytop,maxw):
    cnt=collections.OrderedDict()
    for p in PARTS:
        if p["step"]==n: cnt[p["inv"]]=cnt.get(p["inv"],0)+1
    if not cnt: return 0
    s=52; w=min(maxw,len(cnt)*(s+14)+12); box(x,ytop-78,w,78,PALE)
    for i,(k,m) in enumerate(cnt.items()):
        icon(k,x+10+i*(s+14),ytop-56,s); c.setFillColor(INK); c.setFont("F",14); c.drawString(x+12+i*(s+14),ytop-72,f"{m}x")
    return w

# ---- words for each step: text, callouts (label, box fx, fy in the picture area, point, colour), kind
ST={
 1:("Put two long gray beams on the gray baseplate. Leave 2 empty rows of studs between them, and 1 empty stud at each end.",[("FRONT of the car",.78,.02,"front",GRN)]),
 2:("Add two red bricks between the beams.\nOne goes at the very BACK. For the other one, leave 3 empty studs at the FRONT.",[]),
 3:("Press on the battery. The USB hole goes at the FRONT. The side marked + goes on this side. That is the car's RIGHT side.",[("USB hole = FRONT",.70,.02,"usb",GRN),("+ side = RIGHT",.08,.08,"plus",RED),("2 empty studs",.02,.80,"gap",GREY)]),
 4:("Turn the car around to see the BACK. Slide a yellow bushing onto the motor's shaft, then press on the motor. The gold studs go on the LEFT.",[("Shaft on the + side",.70,.12,"shaft",RED),("Gold studs",.02,.80,"gold",HexColor("#9A6B00")),("Bushing",.80,.60,"bush",BLUE)]),
 5:("Take the car off the baseplate.\nPush the axles through both beams. Use hole 1 from the front and hole 3 from the back.",[("Hole 1 from the front",.44,.0,"a1",BLUE),("Hole 3 from the back",.0,.12,"a2",BLUE)]),
 6:("Push a wheel onto each end of both axles. Leave a tiny gap so the wheels spin easily. Give it a push. Does it roll?",[]),
 7:("At the FRONT, add a green brick. Right behind it, add the CROSSOVER block.",[("Crossover",.24,.02,"x",BLUE)]),
 8:("Add three green bricks behind the crossover.",[]),
 9:("Look from the BACK. Next to the motor, put a RED wire on the + side and a BLACK wire on the other side. Two red bricks go in the middle.",[("Red wire on the + side",.72,.10,"red",RED),("Black wire",.0,.84,"black",INK)]),
 10:("Add the two headlights on top of the crossover. Look for the tiny + and \u2013 marks:\nRight light: + at the back.  Left light: + at the front.",[("+ at the back",.16,.78,"rplus",RED),("+ at the front",.80,.84,"lplus",RED)]),
 11:("Put the black slope between the lights to make the hood. Add the green tile at the front.",[]),
 12:("Add a slide switch on the RIGHT, a long BLACK wire on the LEFT, and a red 2x4 brick in the middle.",[("Light switch",.0,.12,"sw",BLUE),("Black wire 1x4",.72,.86,"bw",INK)]),
 13:("Now build two bridges. RED wire on the RIGHT, BLACK wire on the LEFT. Each bridge joins a headlight to the part behind it.",[("Red bridge",.02,.05,"red",RED),("Black bridge",.80,.82,"black",INK)]),
 14:("Slide the light switch. Do both headlights shine?\nIf one stays dark, turn that light around. If both are dark, press every block down hard.",[("Slide me!",.02,.88,"sw",BLUE)]),
 15:("Turn OFF the light switch. Look from the BACK. Add the REMOTE block. Its + marks go on the + side. Its tall black eye sits over the motor.",[("Remote's eye",.0,.84,"eye",BLUE),("+ marks this side",.64,.02,"plus",RED)]),
 16:("Add the second slide switch at the very BACK. This is the ENGINE switch.",[("Engine switch",.0,.84,"sw",BLUE)]),
 17:("Add the last RED wire on the RIGHT. It joins the remote block to the engine switch.",[("Red bridge",.70,.04,"red",RED)]),
 18:("Turn ON both switches. Point the remote at the car and press any button. Does the shaft spin? From this side it should turn like clock hands. Press again to stop.\nIf it turns the other way, go to page 16.",[]),
 19:("Turn OFF both switches. Add the clear windshield. Then put your yellow driver in the LEFT seat. Keep the space next to the driver empty so the remote's eye can see out.",[("Windshield",.70,.92,"glass",BLUE),("Driver",.04,.90,"driver",HexColor("#9A6B00")),("Keep empty",.72,.02,"seat",RED)]),
 20:("Hook the rubber band around the FRONT wheel, then the BACK wheel, then the yellow bushing. It sits in the grooves. Slide the bushing so the band runs straight.",[("1",.86,.0,"front",GRN),("2",.24,.0,"rear",GRN),("3",.0,.72,"shaft",GRN)]),
}
TEST={14:"TEST 1: LIGHTS",18:"TEST 2: ENGINE"}
def clock(cx,cy,r):
    c.setStrokeColor(GRN); c.setLineWidth(3.5); c.arc(cx-r,cy-r,cx+r,cy+r,-20,220)
    a=math.radians(-20); x,y=cx+r*math.cos(a),cy+r*math.sin(a); c.setFillColor(GRN); p=c.beginPath(); p.moveTo(x-7,y+3); p.lineTo(x+7,y+1); p.lineTo(x-3,y-10); p.close(); c.drawPath(p,fill=1,stroke=0)
def step(n,x):
    w=(W-28)/2; ix=x+16; iw=w-32
    if n in TEST: box(x+8,40,w-16,H-28-34,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",46); c.drawString(ix,H-72,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",46)
    partsbox(n,ix+nw+14,H-26,iw-nw-14)
    if n in TEST: c.setFont("F",19); c.setFillColor(GRN); c.drawString(ix+nw+14,H-62,TEST[n])
    t,calls=ST[n]; ls=[]
    size=12.5; lines=wrap(t,"B",size,iw); base=50+(len(lines)-1)*size*1.3; y=text(t,ix,base,iw,size,"B",INK,1.3)
    py=base+24; ph=H-118-py
    glow=("l","r") if n in (14,18) else ()
    pj=draw(f"s{n:02d}",ix+4,py+8,iw-8,ph-10,glow)
    if n==18:
        gx,gy=ix+62,py+34; c.setFillColor(white); c.setStrokeColor(GRN); c.setLineWidth(1.5); c.circle(gx,gy,33,fill=1,stroke=1); clock(gx,gy+1,22)
        c.setFillColor(HexColor("#5A5E62")); c.rect(gx-8,gy-2,16,6,fill=1,stroke=0); c.rect(gx-3,gy-7,6,16,fill=1,stroke=0)
        q=pj(meta["s18"]["pts"]["shaft"]); c.setStrokeColor(GRN); c.setLineWidth(2); c.line(gx+8,gy+32,q[0],q[1]); c.setFillColor(GRN); c.circle(q[0],q[1],3.6,fill=1,stroke=0)
        c.setFillColor(GRN); c.setFont("F",14); c.drawString(gx+42,gy-5,"Spins like clock hands")
    for lab,fx,fy,k,col in calls:
        ww=max(pdfmetrics.stringWidth(l,"B",10.5) for l in wrap(lab,"B",10.5,80))+14
        callout(lab,min(ix+fx*iw,ix+iw-ww),py+fy*(ph-24),pj(meta[f"s{n:02d}"]["pts"][k]),col)
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items:
        c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
def remote(x,y,s):
    c.saveState(); c.translate(x,y); c.scale(s,s); c.setFillColor(white); c.setStrokeColor(INK); c.setLineWidth(1.5); c.roundRect(0,0,46,120,23,fill=1,stroke=1)
    g=HexColor("#D9912B"); c.setFillColor(g); c.circle(23,100,8,fill=1,stroke=0); c.circle(23,68,19,fill=1,stroke=0); c.setStrokeColor(white); c.setLineWidth(1.4); c.circle(23,68,8,fill=0,stroke=1)
    c.arc(19.5,96,26.5,103,120,300); c.line(23,100,23,105); c.restoreState()

# 1 cover
page[0]+=1; c.setFillColor(HexColor("#58B8F0")); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#6FBF4A")); c.rect(0,0,W,190,fill=1,stroke=0); c.setFillColor(HexColor("#59606B")); c.rect(0,38,W,118,fill=1,stroke=0)
c.setFillColor(white); [c.rect(i*92-10,92,48,8,fill=1,stroke=0) for i in range(10)]
c.setFillColor(HexColor("#FFFFFF")); c.setFont("F",66); c.drawCentredString(W/2,H-84,"SPARK RACER"); c.setFillColor(INK); c.setFont("F",22); c.drawCentredString(W/2,H-116,"Build your own remote control car!")
draw("cover",150,62,W-300,H-200,("l","r")); remote(W-112,190,1.25)
c.setFillColor(white); c.setFont("B",13); c.drawCentredString(W/2,14,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 grown-ups
frame("For the grown-up helper"); y=H-86; cw=(W-2*M-30)/2; x2=M+4+cw+26
c.setFillColor(INK); c.setFont("F",16); c.drawString(M+4,y,"What this car does"); 
yy=bullets(["The slide switch on the right side turns the headlights on and off.","Pressing any button on the remote makes the car go. Pressing again makes it stop. The remote block can only switch on and off, so the car drives forward in a line. It cannot steer or reverse.","The slide switch at the back is a safety switch. With it off, the remote cannot start the motor."],M+4,y-26,cw,13.5,8)
c.setFillColor(INK); c.setFont("F",16); c.drawString(M+4,yy-10,"Good to know before you start")
bullets(["This is a new design. It was checked on a computer for fit, wiring and part counts, but nobody has built a real one yet. Please do the two tests, at steps 14 and 18.","The wheels, motor and rubber band drive are based on the Parade Float in the Expansion Assembly Guide. Running the motor through the remote block is new, so step 18 matters most.","Charge the battery before you begin."],M+4,yy-36,cw,13.5,8)
box(x2-10,52,cw+10,H-116,HexColor("#FFF0EE"),RED,12,2); c.setFillColor(RED); c.setFont("F",16); c.drawString(x2+4,y-10,"Safety")
bullets(["The remote has a coin battery inside. Swallowing one can badly hurt a child in two hours. Keep its cover closed tight. If one is swallowed, get emergency help right away.","Gold studs carry electricity. Never lay metal, such as coins, keys or foil, across them.","Never join the battery's + side straight to its \u2013 side with wire blocks. Use only the battery block from the kit.","If any block feels hot, turn both switches off and lift the remote block off.","Keep hair, fingers and sleeves away from the wheels and the rubber band.","Drive on the floor, away from stairs, water and pets. Small parts are not for children under 3."],x2+4,y-40,cw-18,14,11,RED); end()
# 3 parts
frame("Find these parts"); cnt=collections.Counter(p["inv"] for p in PARTS); cols=6; cwid=(W-2*M)/cols; rh=113
NOTE={"Black axle, 6 long":"48 mm long","Orange wheel":"from either kit","Black wire 1x2":"+1 spare for page 16"}
items=[(k,cnt[k]) for k in ORDER]+[("Remote control",1)]
for i,(k,n) in enumerate(items):
    x=M+(i%cols)*cwid; y=H-72-(i//cols+1)*rh+4
    box(x+3,y,cwid-6,rh-7,PALE,None)
    if k=="Remote control": remote(x+cwid/2-13,y+34,.56)
    else: icon(k,x+(cwid-66)/2,y+34,66)
    c.setFillColor(RED); c.setFont("F",16); c.drawString(x+10,y+rh-27,f"{n}x")
    note=NOTE.get(k); c.setFillColor(INK); fs=9.3; c.setFont("B",fs); ls=wrap(k,"B",fs,cwid-14); yy=y+(22 if (note or len(ls)>1) else 14)
    for l in ls: c.drawCentredString(x+cwid/2,yy,l); yy-=11
    if note: c.setFont("R",8.6); c.setFillColor(GREY); c.drawCentredString(x+cwid/2,y+9,note)
end()
# 4 how to
frame("Before you build"); y=H-92
c.setFillColor(INK); c.setFont("F",17); c.drawString(M+4,y,"Know your car's sides"); pj=draw("s13",M,120,360,330)
callout("FRONT",M+292,132,pj(meta["s13"]["pts"]["front"]),GRN,13); callout("RIGHT side: battery says +",M+4,128,pj(meta["s13"]["pts"]["right"]),RED,12,130); callout("BACK",M+8,408,pj(meta["s13"]["pts"]["back"]),BLUE,13)
text("LEFT and RIGHT mean the driver's left and right. The driver looks out of the FRONT.",M+6,86,350,13,"B")
x=432; c.setFillColor(INK); c.setFont("F",17); c.drawString(x,y,"Four builder rules"); y-=36
for n,(h,t) in enumerate([("Blue glow = new part","Every new part has a blue line around it."),("Gold studs are magic","Gold studs carry electricity. Put them in just the right spots."),("Match the + and \u2013","Lights and the remote block only work the right way around."),("Press down hard","Loose blocks are the number one reason things don't work.")],1):
    c.setFillColor(SUN); c.circle(x+18,y-8,18,fill=1,stroke=0); c.setFillColor(INK); c.setFont("F",19); c.drawCentredString(x+18,y-15,str(n)); c.setFont("F",15); c.drawString(x+48,y,h); text(t,x+48,y-19,268,13); y-=82
end()
# steps
for a in range(1,21,2):
    frame(); step(a,14); c.setStrokeColor(SUN); c.setLineWidth(3); c.line(W/2,44,W/2,H-30); step(a+1,W/2); end()
# drive
frame("Time to drive!"); draw("drive",M+70,150,375,330,("l","r")); remote(M+12,330,1.25)
x=492; y=H-100
for n,(h,t) in enumerate([("Put the car on the floor","A hard, flat floor is best. Point it at a long, clear space."),("Lights on","Slide the switch on the right side."),("Engine on","Slide the switch at the back. If the car zooms off right away, press the remote once."),("GO!","Point the remote at the car. Press any button."),("STOP!","Press any button again."),("All done?","Turn off both switches. Putting the car away for days? Lift off the remote block so it can't use up the battery.")],1):
    c.setFillColor(GRN if n<5 else RED); c.circle(x+17,y-5,17,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",18); c.drawCentredString(x+17,y-11.5,str(n)); c.setFillColor(INK); c.setFont("F",15); c.drawString(x+44,y,h); y=min(text(t,x+44,y-18,226,12.5)-16,y-58)
box(M+4,58,436,80,CREAM,SUN); c.setFillColor(INK); c.setFont("F",14); c.drawString(M+18,116,"Try this!"); text("Set up a finish line and press STOP at just the right time. Who can park closest? The car goes straight, so turn it by hand to aim it.",M+18,97,408,12.5); end()
# flip
frame("Goes backward? Turn the motor around"); pj=draw("flip",M,70,410,400); P=meta["flip"]["pts"]
callout("Shaft now on the LEFT",M+6,86,pj(P["shaft"]),RED,12,120); callout("BLACK bridge goes here",M+250,440,pj(P["black"]),INK,12,110)
x=470; y=text("Only do this if the shaft turned the wrong way at step 18, or your car drives backward.",x,H-96,285,13.5,"B",RED)-10
for n,t in enumerate(["Turn off both switches. Take off the rubber band.","Take off the red bridge at the back, the engine switch, and the remote block.","Lift the motor off. Turn it around so the shaft pokes out on the LEFT. Press it back on.","Put the remote block and the engine switch back just the way they were.","Put a BLACK 1x2 wire on the LEFT, from the remote block to the engine switch. Leave the red bridge off.","Put the bushing on the shaft. Put the rubber band on the LEFT wheels, just like step 20."],1):
    c.setFillColor(BLUE); c.circle(x+13,y-2,13,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",14); c.drawCentredString(x+13,y-7,str(n)); y=min(text(t,x+36,y+2,250,12.5)-14,y-42)
end()
# trouble
frame("Fix-it page"); rows=[("Nothing works","Charge the battery. Press every block down hard. Then turn the light switch off and on again. The battery can fall asleep, and this wakes it up."),
 ("One headlight is dark","Turn that light around so its + and \u2013 match step 10. Press it down hard."),
 ("Both headlights are dark","Check the two bridges from step 13. Check that the crossover is the block under the lights."),
 ("The remote does nothing","Is the engine switch on? Is there a plastic tab to pull out of the remote? Point it at the car from in front and move closer. Check that the remote block's + marks are on the + side."),
 ("The shaft spins but the car sits still","Push the bushing and the wheels on tight. Check that the band sits in all three grooves. If a wheel rubs, pull it out a tiny bit."),
 ("The band pops off","Slide the bushing in or out until the band runs straight. Try another yellow band."),
 ("The car drives backward","Turn the motor around. See page 16."),
 ("The car stops on carpet","Try a hard floor. Charge the battery."),
 ("The motor hums but won't turn","Turn the engine switch off right away. Something is stuck. Take off the band and see if the wheels roll freely.")]
y=H-84
for i,(a,b) in enumerate(rows):
    ls=wrap(b,"R",13.5,W-2*M-264); la=wrap(a,"B",13.5,218); h=max(max(len(ls),len(la))*17.3+17,40)
    if i%2==0: box(M,y-h+12,W-2*M,h,PALE,None,6)
    text(a,M+12,y-6,218,13.5,"B",BLUE); text(b,M+250,y-6,W-2*M-264,13.5); y-=h+3
end()
# circuit
frame("How the electricity flows")
def node(x,y,w,h,t,col,fg=white,sub=None):
    box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",14); c.drawCentredString(x+w/2,y+h/2+(3 if sub else -5),t)
    if sub: c.setFont("B",10); c.drawCentredString(x+w/2,y+h/2-13,sub)
def wire(pts,col):
    c.setStrokeColor(col); c.setLineWidth(4); c.setLineJoin(1); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1)
    (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-11*ux+6*uy,y1-11*uy-6*ux); p.lineTo(x1-11*ux-6*uy,y1-11*uy+6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
by=235; node(50,by,110,130,"BATTERY","#F5DE1E",INK)
top=400; bot=300-35
wire([(160,345),(195,345),(195,420),(235,420)],RED); node(235,395,130,50,"LIGHT SWITCH","#41454F")
wire([(365,420),(560,420)],RED); node(560,395,150,50,"HEADLIGHTS","#E9D98A",INK)
wire([(710,420),(745,420),(745,480),(105,480),(105,365)],INK)
wire([(160,275),(235,275)],RED); node(235,250,142,50,"REMOTE BLOCK","#41454F",white,"needs a remote press")
wire([(377,275),(415,275)],RED); node(415,250,148,50,"ENGINE SWITCH","#41454F"); wire([(563,275),(600,275)],RED); node(600,250,110,50,"MOTOR","#F47B12",INK)
wire([(710,275),(745,275),(745,205),(105,205),(105,235)],INK)
c.setFont("B",11); c.setFillColor(RED); c.drawString(166,352,"+"); c.drawString(166,282,"+"); c.setFillColor(INK); c.drawString(300,487,"back to \u2013"); c.drawString(300,212,"back to \u2013")
y=text("Electricity leaves the battery's + side, does a job, and comes back to the \u2013 side. A path with no gaps is called a circuit. A switch makes a gap. No path, no power!",M+10,168,W-2*M-20,14,"B")-6
text("The lights and the motor have their own paths. That is why the headlights can stay on while the car is stopped. The motor needs two things: the engine switch ON and a press on the remote.",M+10,y,W-2*M-20,13.5); end()
c.save(); print("pages",page[0],"bytes",os.path.getsize(OUT))
