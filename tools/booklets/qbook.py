import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,"book.py"),encoding="utf-8").read().split("# ---- words for each step")[0]
for a,b in [("from car import PARTS","from quiz import PARTS"),('os.path.join(HERE,"shots")','os.path.join(HERE,"qshots")'),("Spark Racer: a remote control car","Quiz Buzzers: a two-player button game"),("col=np.array([255,226,60.])","col=np.array(GCOL[g])")]:
    assert src.count(a)==1,a; src=src.replace(a,b)
GCOL={"l1":[110,255,130.],"l2":[255,80,70.]}
exec(src)
PURP=HexColor("#6B3FA0"); GOLD=HexColor("#9A6B00")
def num(x,y,n,col,r=16): c.setFillColor(col); c.circle(x+r,y,r,fill=1,stroke=0); c.setFillColor(white); c.setFont("F",r*1.05); c.drawCentredString(x+r,y-r*.37,str(n))
def head(t,x,y,s=16,col=INK): c.setFillColor(col); c.setFont("F",s); c.drawString(x,y,t)
def bullets(items,x,y,w,size=13,gap=7,col=BLUE):
    for b in items: c.setFillColor(col); c.circle(x+4,y+size*.32,3.2,fill=1,stroke=0); y=text(b,x+15,y,w-15,size)-gap
    return y
# 1 cover
page[0]+=1; c.setFillColor(HexColor("#4B2E83")); c.rect(0,0,W,H,fill=1,stroke=0)
c.saveState(); c.setFillColor(HexColor("#5B3C99"))
for i in range(0,24,2):
    p=c.beginPath(); a,b=math.radians(i*15),math.radians((i+1)*15); p.moveTo(W/2,250); p.lineTo(W/2+900*math.cos(a),250+900*math.sin(a)); p.lineTo(W/2+900*math.cos(b),250+900*math.sin(b)); p.close(); c.drawPath(p,fill=1,stroke=0)
c.restoreState()
c.setFillColor(SUN); c.setFont("F",68); c.drawCentredString(W/2,H-96,"QUIZ BUZZERS"); c.setFillColor(white); c.setFont("F",23); c.drawCentredString(W/2,H-134,"Who can press first?")
draw("cover",66,96,W-132,350,("l1",))
c.setFillColor(white); c.setFont("B",14); c.drawCentredString(W/2,58,"A game for two players and a quizmaster"); c.setFont("B",11.5); c.drawCentredString(W/2,34,"Uses parts from the SparkBlocks Intro Kit and Expansion Kit"); end()
# 2 parts + grown-up
frame("Find these parts"); cnt=collections.Counter(p["inv"] for p in PARTS); cw=(W-2*M)/7; rh=122
for i,k in enumerate(ORDER):
    x=M+(i%7)*cw; y=H-70-(i//7+1)*rh; box(x+4,y,cw-8,rh-8,PALE,None); icon(k,x+(cw-76)/2,y+30,76); c.setFillColor(RED); c.setFont("F",17); c.drawString(x+12,y+rh-29,f"{cnt[k]}x"); c.setFillColor(INK); fs=9
    while pdfmetrics.stringWidth(k,"B",fs)>cw-12: fs-=.2
    c.setFont("B",fs); c.drawCentredString(x+cw/2,y+13,k)
y=H-70-2*rh-34; w2=(W-2*M-24)/2
head("For the grown-up helper",M+4,y,15); bullets(["Charge the battery first.","This is a new design. Its fit, wiring and part counts were checked on a computer, but nobody has built a real one yet. Step 8 is the test.","You can charge it without taking it apart. The charging hole is in the gap at the left end."],M+4,y-22,w2,12.5,5)
x=M+w2+24; box(x-8,72,w2+6,y-52,HexColor("#FFF0EE"),RED,10,1.8); head("Safety",x+4,y-1,15,RED); bullets(["Gold studs carry electricity. Never lay metal, such as coins, keys or foil, across them.","Never use wire blocks to join the battery's + side straight to its \u2013 side.","If a block feels hot, stop and take the red wires off.","Small parts are not for children under 3."],x+4,y-23,w2-12,12.5,5,RED); end()
# steps
ST={1:("Put four long blue beams side by side. The battery will hold them together in the next step.",[]),
 2:("Press the battery on the middle. Leave 4 empty studs at each end.\nThe side marked \u2013 faces YOU. The charging hole faces LEFT, so the 2 gold studs are on the RIGHT.",[("Charging hole faces LEFT",.02,.86,"usb",GRN),("\u2013 side faces YOU",.36,.0,"minus",INK)]),
 3:("LEFT end: one green brick at the front and one at the back. Leave a gap between them for the charging plug.\nRIGHT end: two red bricks.",[("Leave this gap",.0,.88,"gap",BLUE)]),
 4:("Fill the back row. From the left: 1 empty stud, a RED wire, a RED wire, the small red brick, a RED wire, 1 empty stud.\nThe last wire sits on the battery's gold stud.",[("On the gold stud",.44,.96,"gold",GOLD),("1 empty stud",.0,.90,"skip1",BLUE),("1 empty stud",.84,.90,"skip2",BLUE)]),
 5:("Fill the front row. From the left: 1 empty stud, the green light, the BLACK wire, the small red brick, the clear light.\nThe green light's + mark points LEFT. The clear light works either way around.",[("+ out here",.0,.30,"p1",RED),("Either way is fine",.80,.86,"p2",BLUE)]),
 6:("Join the rows with 4 wires on top. RED ones go at the back and BLACK ones at the front.\nShort wires go on the left. Long wires go on the right. Gold studs must touch gold studs.",[("RED at the back",.62,.96,"r",RED),("BLACK at the front",.55,.0,"k",INK)]),
 7:("Now add the buttons. Each one is a bridge from a red wire to a light. Press down hard on both ends.\nPut the yellow round brick in the middle, with 3 empty studs on each side. This is the TUG BRICK. It keeps score.",[("Bridge!",.0,.88,"b1",BLUE),("Bridge!",.86,.90,"b2",BLUE),("Tug brick",.46,.98,"m",GOLD)]),
 8:("Press each button. Does its light shine?\nIf green stays dark, turn the green light around. If both are dark, press every block down hard.",[])}
def step(n,y0,h):
    x=26; tw=218
    if n==8: box(20,y0+3,W-40,h-6,CREAM,SUN,12,2.5)
    c.setFillColor(BLUE); c.setFont("F",44); c.drawString(x+6,y0+h-52,str(n))
    if n==8: head("TEST TIME!",x+48,y0+h-46,20,GRN); ty=y0+h-88
    else: partsbox(n,x+48,y0+h-12,280); ty=y0+h-112
    t,calls=ST[n]; text(t,x+8,ty,tw-8,12.8,"B",INK,1.3)
    ix=x+tw+18; iw=W-34-ix; pj=draw(f"s{n:02d}",ix,y0+12,iw,h-24,("l1","l2") if n==8 else ())
    for lab,fx,fy,k,col in calls:
        ww=pdfmetrics.stringWidth(lab,"B",10.5)+14; callout(lab,min(ix+fx*iw,ix+iw-ww),y0+12+fy*(h-46),pj(meta[f"s{n:02d}"]["pts"][k]),col,w=400)
for a in (1,3,5,7):
    frame(); h=(H-60)/2; step(a,32+h,h-4); c.setStrokeColor(SUN); c.setLineWidth(3); c.line(34,32+h-3,W-34,32+h-3); step(a+1,28,h-4); end()
# rules
frame("How to play"); pj=draw("play",M+6,H-262,430,180,("l1",)); P=meta["play"]["pts"]
callout("Player 1: GREEN",M+6,H-96,pj(P["p1"]),GRN,11,200); callout("Player 2: RED or BLUE",M+310,H-96,pj(P["p2"]),RED,11,200); callout("Quizmaster sits on this side",M+140,H-278,(M+221,H-252),PURP,11,300)
y=H-312
for n,t in enumerate(["The quizmaster reads a question out loud. Keep fingers OFF the buttons until the question is finished.","Know the answer? Press and hold your button!","The quizmaster watches the lights. The FIRST light to shine gets to answer.","Right answer: move the tug brick 1 stud toward you. Wrong answer: the other player gets a try.","Pull the tug brick all the way to your end of the yellow battery and you WIN! Put it back in the middle to play again."],1): num(M+4,y,n,[GRN,GRN,GRN,GRN,RED][n-1],13); y=min(text(t,M+42,y-3,392,12.8)-10,y-38)
x=500; box(x,H-330,W-x-M,258,CREAM,SUN); head("Quizmaster tips",x+16,H-98,16); bullets(["Look at both lights, not at the players' hands.","Did both lights come on together? Call it a tie and ask a new question.","Pressing too early? The other player answers first.","The lights do not lock. If both players hold their buttons, both lights shine. So watch for the first one!"],x+16,H-124,W-x-M-30,12.8,7)
box(x,40,W-x-M,230,PALE,None); head("More games to try",x+16,246,16); bullets(["Clap Race: press when the quizmaster claps.","Turn the clear light around. Red becomes blue, or blue becomes red!","Three-second rule: answer before the quizmaster counts to 3.","Make up your own questions and be the quizmaster."],x+16,222,W-x-M-30,12.8,7); end()
# questions
frame("Quiz questions"); Q=[("Animals",GRN,[("What is a baby dog called?","A puppy"),("How many legs does a spider have?","8"),("What do bees make?","Honey"),("What is the biggest animal in the world?","The blue whale"),("What is the fastest animal on land?","The cheetah")]),
 ("Numbers",BLUE,[("What is 5 + 6?","11"),("What is 10 take away 4?","6"),("How many sides does a triangle have?","3"),("How many minutes are in one hour?","60"),("What is double 8?","16")]),
 ("Earth and space",PURP,[("What planet do we live on?","Earth"),("Which star is closest to Earth?","The Sun"),("What do we call frozen water?","Ice"),("Which planet is the biggest one going around our Sun?","Jupiter"),("What goes around the Earth and shines at night?","The Moon")]),
 ("Electricity",RED,[("What do we call a loop that electricity flows around?","A circuit"),("Which studs carry electricity on SparkBlocks?","The gold ones"),("What marks do you match on a light?","+ and \u2013"),("What part gives our game its power?","The battery"),("What color wire do we usually use on the + side?","Red")])]
qw=(W-2*M-16)/2; qh=226
c.setFillColor(GREY); c.setFont("R",12.5); c.drawRightString(W-M-4,H-52,"Quizmaster only! The answers are in color.")
for i,(t,col,qs) in enumerate(Q):
    x=M+(i%2)*(qw+16); top=H-68-(i//2)*(qh+10); box(x,top-qh,qw,qh,white,col,10,2); c.setFillColor(col); c.roundRect(x,top-30,qw,30,10,fill=1,stroke=0); c.rect(x,top-30,qw,12,fill=1,stroke=0); head(t,x+14,top-22,15,white); y=top-49
    for q,a in qs: y=text(q,x+14,y,qw-28,12.5); y=text(a,x+14,y,qw-28,12.5,"B",col)-5.5
end()
# circuit + fix-it
frame("How it works, and how to fix it")
def node(x,y,w,h,t,col,fg=white): box(x,y,w,h,HexColor(col),INK,8,1.5); c.setFillColor(fg); c.setFont("F",13); c.drawCentredString(x+w/2,y+h/2-4.5,t)
def wire(pts,col):
    c.setStrokeColor(col); c.setLineWidth(4); p=c.beginPath(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p,fill=0,stroke=1)
    (x0,y0),(x1,y1)=pts[-2],pts[-1]; d=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/d,(y1-y0)/d; c.setFillColor(col); p=c.beginPath(); p.moveTo(x1,y1); p.lineTo(x1-11*ux+6*uy,y1-11*uy-6*ux); p.lineTo(x1-11*ux-6*uy,y1-11*uy+6*ux); p.close(); c.drawPath(p,fill=1,stroke=0)
cx=W/2; yt=H-130; yb=H-222
node(cx-62,yb-6,124,yt-yb+48,"BATTERY","#F5DE1E",INK)
for s,lc,lt,fg in ((-1,"#3FA864","GREEN LIGHT",white),(1,"#D01012","RED LIGHT",white)):
    bx=cx+s*235; node(bx-62,yt-6,124,38,"BUTTON","#41454F"); node(bx-62,yb-2,124,38,lt,lc,fg)
    wire([(cx+s*62,yt+13),(bx-s*62,yt+13)],RED); wire([(bx,yt-6),(bx,yb+36)],RED); wire([(bx-s*62,yb+17),(cx+s*62,yb+17)],INK)
    c.setFont("B",11.5); c.setFillColor(RED); c.drawCentredString(cx+s*118,yt+20,"+ red wire"); c.setFillColor(INK); c.drawCentredString(cx+s*118,yb+24,"back to \u2013")
y=text("Each player has a path of their own. A button makes a gap in the path. Press it and the gap closes, so electricity can flow and the light shines. Let go and the gap opens again.",M+8,H-254,W-2*M-16,13.5,"B")-12
for i,(a,b) in enumerate([("Nothing lights up","Press every block down hard. Charge the battery. Then press the button again, in case the battery was asleep."),("Green stays dark","Turn the green light around. Its + mark goes toward the LEFT end."),("The GREEN side is dead","Check the 2 bridges on the left and the long bridges on the right. Gold studs must touch gold studs."),("One button does nothing","Check that both ends of the button sit on gold studs: one on the red wire and one on the light."),("A light is on all the time","The button is stuck down, or a wire block is where the button should be."),("The light flickers","A block is loose. Press down on the red wire, the light and both ends of the button."),("How do I charge it?","Plug the charging cable in at the left end. The gap between the two green bricks is there for the plug.")]):
    ls=wrap(b,"R",13,W-2*M-226); h=max(len(ls)*16+10,30)
    if i%2==0: box(M,y-h+13,W-2*M,h,PALE,None,6)
    text(a,M+12,y-5,190,13,"B",BLUE); text(b,M+212,y-5,W-2*M-226,13); y-=h+2
end()
c.save(); print("pages",page[0],os.path.getsize(OUT))
