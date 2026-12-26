import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"book.py"),encoding="utf-8").read().split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from traffic import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"tshots")'),("Spark Racer: a remote control car","Traffic Light: a red and green light for the Spark Racer"),("col=np.array([255,226,60.])","col=np.array(GCOL[g])"),("(w*.085)","(w*GR.get(name,.085))")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
GCOL={"g":[110,255,130.],"r":[255,80,70.],"l":[255,226,60.]}; GR={"cover":.05}
_r=GCOL["r"]
exec(src)
def num(x,y,n,col,r=13): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
# 1 cover
page[0]+=1; c.setFillColor(HexColor("#8FD3F5")); c.rect(0,0,W,H,fill=1,stroke=0); c.setFillColor(HexColor("#6FBF4A")); c.rect(0,0,W,300,fill=1,stroke=0); c.setFillColor(HexColor("#59606B")); c.rect(0,62,W,190,fill=1,stroke=0); c.setFillColor(white); [c.rect(i*92-10,150,48,8,fill=1,stroke=0) for i in range(10)]
c.setFillColor(HexColor("#C4141A")); c.setFont("F",66); c.drawCentredString(W/2,H-88,"TRAFFIC LIGHT"); c.setFillColor(INK); c.setFont("F",22); c.drawCentredString(W/2,H-122,"Red means STOP. Green means GO!")
draw("cover",36,84,W-72,390,("g","l")); c.setFillColor(white); c.setFont("B",13.5); c.drawCentredString(W/2,36,"You can build it and the Spark Racer at the same time"); c.setFont("B",11); c.drawCentredString(W/2,16,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 parts
frame("Find these parts"); cnt=collections.Counter(p["inv"] for p in PARTS); cw=(W-2*M)/6; rh=116
for i,k in enumerate(ORDER):
    x=M+(i%6)*cw; y=H-68-(i//6+1)*rh; box(x+3,y,cw-6,rh-7,PALE,None); icon(k,x+(cw-70)/2,y+30,70); c.setFillColor(RED); c.setFont("F",16); c.drawString(x+10,y+rh-27,f"{cnt[k]}x"); c.setFillColor(INK); c.setFont("B",9.6); c.drawCentredString(x+cw/2,y+13,k)
y=H-68-2*rh-30; w2=(W-2*M-24)/2
head("For the grown-up helper",M+4,y,15); bullets(["You also need a USB-C cable and a phone or tablet charger. This light has no battery, so the car can keep the battery block.","Look closely: the black WIRE has gold studs. The black BRICK does not.","This is a new design. Its fit, wiring and part counts were checked on a computer, but nobody has built a real one yet. Steps 6 and 10 are the tests."],M+4,y-22,w2,12.5,5)
x=M+w2+24; box(x-8,52,w2+6,y-32,HexColor("#FFF0EE"),RED,10,1.8); head("Safety",x+4,y-1,15,RED); bullets(["A grown-up plugs in the charger. Use a normal 5 volt USB charger that isn't damaged.","Unplug it before you add or move blocks, and when you finish playing.","Gold studs carry electricity. Keep coins, keys and foil away.","Never use wire blocks to join the + end straight to the \u2013 end.","Keep the cable off the road so nobody trips.","Small parts are not for children under 3."],x+4,y-22,w2-14,12,4,RED); end()
ST={1:("Press the yellow USB block onto the gray baseplate, right at the LEFT edge. Leave 1 empty row in front of it.\nThe \u2013 mark goes at the FRONT. The plug hole points LEFT, off the edge.",[("Plug hole on this side",.0,.86,"hole",GRN),("\u2013 at the FRONT",.42,.0,"minus",INK),("+ at the BACK",.56,.90,"plus",RED)]),
 2:("Put a red brick right next to it.",[]),
 3:("Add a button at the front and a RED wire at the back. Put the green tile in front of the button. It means: this is the GREEN button.",[("Green button",.70,.0,"b",GRN),("Red wire",.70,.88,"w",RED)]),
 4:("Add the green light at the front. Its \u2013 end sits on the yellow block. Its + end sits on the button.\nPut a RED wire across the back. It joins the yellow block to the other red wire.",[("+ end here",.60,.0,"p",RED),("Red wire",.62,.90,"w",RED)]),
 5:("Add a RED wire on the right side. It goes from the back wire to the button.",[("Red wire",.80,.88,"w",RED)]),
 6:("Ask a grown-up to plug in the cable. Press the green button. Does the green light shine?\nUNPLUG the cable when you are done.\nStill dark? With the cable unplugged, turn the green light around and test again.",[("Press me!",.72,.0,"b",GRN)]),
 7:("At the back, stack a RED 1x3 wire. Line up the RIGHT ends, gold on gold.\nAt the left, add the BLACK wire with gold studs. It points to the back.\nPut the plain black brick next to it.",[("Black wire",.0,.86,"bw",INK),("Plain black brick",.66,.0,"bb",GREY),("Red wire",.70,.90,"rw",RED)]),
 8:("Put the clear red + blue light on top at the front. Any way around is fine.\nStack one more RED 1x3 wire at the back, gold on gold.",[("Red + blue light",.0,.88,"r",BLUE),("Red wire",.70,.90,"w",RED)]),
 9:("Now the top! The second button goes from the light to the back wire. Put the red tile next to it. It means: this is the RED button.",[("Red button",.68,.88,"b",RED),("Red tile",.0,.86,"t",RED)]),
 10:("Ask a grown-up to plug it in again. Press the top button. Does it shine RED?\nIf it shines BLUE, unplug it, lift off the top, and turn the clear light around.",[("Press me!",.68,.88,"b",RED)])}
TEST={6:"TEST 1: GREEN",10:"TEST 2: RED"}
def step(n,y0,h):
    x=26; tw=240
    if n in TEST: box(20,y0+3,W-40,h-6,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",44); c.drawString(x+6,y0+h-52,str(n)); nw=pdfmetrics.stringWidth(str(n),"F",44)
    if n in TEST: head(TEST[n],x+nw+18,y0+h-46,18,GRN if n==6 else RED); ty=y0+h-86
    else: partsbox(n,x+nw+18,y0+h-12,tw-46); ty=y0+h-112
    t,calls=ST[n]; text(t,x+8,ty,tw-8,12.5,"B",INK,1.28)
    ix=x+tw+14; iw=W-34-ix; pj=draw(f"s{n:02d}",ix,y0+8,iw,h-16,{6:("g",),10:("r",)}.get(n,()))
    for lab,fx,fy,k,col in calls:
        ww=pdfmetrics.stringWidth(lab,"B",10.5)+14; callout(lab,min(ix+fx*iw,ix+iw-ww),y0+12+fy*(h-46),pj(meta[f"s{n:02d}"]["pts"][k]),col,w=400)
for a in (1,3,5,7,9):
    frame(); h=(H-60)/2; step(a,32+h,h-4); c.setStrokeColor(SUN); c.setLineWidth(3); c.line(34,32+h-3,W-34,32+h-3); step(a+1,28,h-4); end()
# play
frame("Red light, green light!"); pj=draw("play",M,H-322,400,250,("r",)); P=meta["play"]["pts"]
callout("STOP button",M+300,H-104,pj(P["br"]),RED,11,200); callout("GO button",M+318,H-312,pj(P["bg"]),GRN,11,200)
head("Race with the Spark Racer",M+4,H-350,16); y=H-376
for n,t in enumerate(["One player is the TRAFFIC OFFICER. The other player is the DRIVER with the remote.","Officer: press and HOLD the green button. Driver: press the remote to GO!","Officer: let go of green, then press and hold red. Driver: press the remote to STOP, fast!","Did the car roll past the light on red? Carry it back to the start line.","Reach the finish line and you win. Then swap jobs!"],1): num(M+4,y,n,GRN if n<5 else RED); y=min(text(t,M+42,y-3,392,12.6)-9,y-34)
x=500; bw=W-x-M; box(x,H-300,bw,230,CREAM,SUN); head("No car? Use your feet!",x+16,H-98,16); bullets(["Green: everybody tiptoes forward.","Red: everybody freezes.","Still moving on red? Go back to the start.","The first one to touch the traffic light is the next officer."],x+16,H-124,bw-30,13,8)
box(x,40,bw,258,PALE,None); head("Officer tips",x+16,272,16); bullets(["Stand the light beside the road, near the finish line, with the lights facing the car.","The lights shine only while you hold the button.","Want lights that stay on? Use slide switches in place of the buttons. The Spark Racer needs them, so take it apart first.","Police light: unplug it and turn the clear light around to get blue."],x+16,248,bw-30,12.8,7); end()
# how + fix
frame("How it works, and how to fix it")
def node(x,y,w,h,t,col,fg=white): box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",13); c.drawCentredString(x+w/2,y+h/2-4.5,t)
def wire(pts,col):
    c.setStrokeColor(col); c.setLineWidth(4); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1)
    (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-11*ux+6*uy,y1-11*uy-6*ux); p.lineTo(x1-11*ux-6*uy,y1-11*uy+6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
cx=W/2; yt=H-124; yb=H-210; node(cx-62,yb-6,124,yt-yb+48,"USB BLOCK","#F5DE1E",INK)
for s,lc,lt in ((-1,"#3FA864","GREEN LIGHT"),(1,"#D01012","RED LIGHT")):
    bx=cx+s*235; node(bx-68,yt-6,136,38,"GREEN BUTTON" if s<0 else "RED BUTTON","#41454F"); node(bx-68,yb-2,136,38,lt,lc)
    wire([(cx+s*62,yt+13),(bx-s*68,yt+13)],RED); wire([(bx,yt-6),(bx,yb+36)],RED); wire([(bx-s*68,yb+17),(cx+s*62,yb+17)],INK)
    c.setFont("B",11.5); c.setFillColor(RED); c.drawCentredString(cx+s*115,yt+20,"+ red wires"); c.setFillColor(INK); c.drawCentredString(cx+s*115,yb+24,"back to \u2013")
y=text("Each light has its own path and its own button. Press a button and the path is complete, so electricity flows and the light shines. Let go and the light turns off.",M+8,H-242,W-2*M-16,13.2,"B")-10
for i,(a,b) in enumerate([("Nothing lights up","Is the charger plugged into the wall? Is the cable pushed all the way in? Press every block down hard."),("Green stays dark","Unplug it and turn the green light around. Its + end sits on the button."),("The top light stays dark","Press down the black wire, the clear light and the top button. Check that the back wires line up at their RIGHT ends."),("It shines blue, not red","Unplug it and turn the clear light around."),("A light flashes, then dims","The charger may be too weak. Try a different one."),("Both lights shine","Both buttons are pressed. Let go of one!"),("A block feels hot","Unplug it right away. Then check every block against the pictures.")]):
    ls=wrap(b,"R",12.8,W-2*M-226); h=max(len(ls)*16.4+13,33)
    if i%2==0: box(M,y-h+13,W-2*M,h,PALE,None,6)
    text(a,M+12,y-4,196,12.8,"B",BLUE); text(b,M+212,y-4,W-2*M-226,12.8); y-=h+2
end()
c.save(); print("pages",page[0],os.path.getsize(OUT))
