"""Renders every picture the helicopter booklet needs, in parallel. Same helpers as pshots.py.
usage: hshots.py [picture names]   (no names = all)"""
import sys, os, json, copy, time
from concurrent.futures import ProcessPoolExecutor
from car import S, P, BLK
from heli import PARTS, LAST, NOSE, SHAFT
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"hshots"); NB="#41454F"
def prep(ps):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==BLK: p["color"]=NB
    return ps
FL=(222,34); HIGH=(222,48); BL=(-43,36)
VIEW={1:HIGH,2:HIGH,3:(-43,40),4:HIGH,5:HIGH,6:HIGH,7:HIGH,8:(228,54),9:HIGH,10:(212,30),11:(226,50),12:(222,54),13:(222,40),14:(222,40),15:(-48,38),16:(-48,34),
      17:(236,50),18:(-60,28),19:(-62,26),20:(212,44),21:(222,24),22:(222,30),23:(212,28)}
mm=lambda x,y,z:(x*S,y*S,z*P)
sx,sy=SHAFT[0]/S,SHAFT[1]/S
PTS={1:{"front":(1,-.5,-5.5)},3:{"usb":(11,2,1.5),"plus":(4.1,0,1.2),"g1":(3.5,.5,3.5)},4:{"plus":(0,1.05,1.5)},5:{"sw":(2,.5,7),"bw":(2,3.5,6.4)},
 6:{"nose":(1.5,2,6.3),"gold":(3.5,3.5,6.4)},7:{"beam":(12,1.5,6.3),"usb":(11,2,1.5)},8:{"red":(8,.5,6.4),"black":(8,3.5,6.4)},9:{"plus":(0,1.0,7.5)},
 10:{"sw":(2,.5,7.2),"w":(0,2,1.5),"r":(0,2,7.5)},11:{"sw":(5,.5,10.2),"bw":(5,3.5,9.4)},12:{"g1":(9.5,.5,9.4),"g2":(9.5,3.5,9.4),"h1":(11,.5,7.5)},
 13:{"gold":(6.5,.5,12.5),"rod":(sx,sy,16.5)},14:{"rod":(sx,sy,16.5),"sw":(5,.5,10.2)},15:{"rod":(17,-1.4,9),"gold":(17,3.5,12.5),"curve":(12,1.5,8.8)},16:{"fin":(19,1.5,15.2)},
 17:{"red":(11,.5,7.5),"black":(11,3.5,7.5),"plug":(16,2,10.8)},18:{"wheel":(17,-1,12.2)},19:{"wheel":(17,-1,9),"sw":(5,.5,10.2)},20:{"glass":(1.5,2,12.2),"pilot":(3,2,9.6),"co":(5,2,9.6)},
 22:{"rod":(sx,sy,15),"fan":(sx-2,sy-1,21)},23:{"sw":(5,.5,10.2),"sw2":(2,.5,7.2),"w":(0,2,1.5),"r":(0,2,7.5),"fan":(sx+1.5,sy-1.5,21)},
 "sides":{"nose":(0,2,1.5),"left":(6,0,1.5),"tail":(20,1,4.5),"right":(4.5,4,8)}}
LAMPS={"w":(0,2,1.5),"r":(0,2,7.5)}; PTS["cover"]=PTS["fly"]=LAMPS
def job(a):
    name,ps,view,new,frame,w,pts,glow=a
    from render import render,Cam
    im,pj=render(prep(ps),Cam(*view),w,new,frame=prep(frame) if frame else None,glow=glow); im.save(os.path.join(OUT,name+".png"))
    return name,{"size":im.size,"pts":{k:pj(mm(*v)) for k,v in pts.items()}}
def lit(ps,lights=False,engine=False):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["kind"] in ("ledy","rainbow") and lights: p["lit"]=True; p["litc"]=("#FF4A4A","#FFC23A","#3FCB5A","#4A86FF")
        if p["kind"]=="switch": p["on"]=lights if p["sid"]=="lights" else engine
    return ps
def apart(gap_pin,gap_fan):
    ps=copy.deepcopy([p for p in PARTS if p["step"]==21])
    for p in ps: p["z0"]+={"pin":gap_pin,"fan":gap_fan}.get(p["kind"],0); p["empty"]=gap_fan>0
    return ps
def jobs():
    J=[]
    for n in range(1,LAST+1):
        if n==21: J.append(("s21",apart(13,29),VIEW[n],[0,1,2],None,1000,{},False)); J.append(("rotor",apart(0,0),VIEW[n],[],None,700,{},False)); continue
        if n in NOSE: ps=[p for p in PARTS if p["step"] in NOSE and p["step"]<=n]; fr=[p for p in PARTS if p["step"] in NOSE]
        elif n<NOSE[0]: ps=[p for p in PARTS if p["step"]<=n]; fr=[p for p in PARTS if p["step"]<=3]
        else: ps=[p for p in PARTS if p["step"]<=n]; fr=[p for p in PARTS if p["step"]<=(6 if n==6 else 18 if n<19 else n)]
        if 7<=n<=14: fr=[p for p in PARTS if p["step"]<=14 and p["inv"]!="Blue beam 1x16" ]+[dict(PARTS[0],x=4,y=1,z=3,dx=16)]
        new=[i for i,p in enumerate(ps) if p["step"]==n or (n==6 and p["step"] in NOSE) or (n==22 and p["step"]==21)]
        if n==10: ps=lit(ps,lights=True)
        if n in (14,19): ps=lit(ps,engine=True)
        if n==23: ps=lit(ps,True,True)
        J.append((f"s{n:02d}",ps,VIEW[n],new,fr,1300,PTS.get(n,{}),True))
    J.append(("cover",lit(PARTS,True,True),(214,24),[],None,2000,LAMPS,False)); J.append(("fly",lit(PARTS,True,True),(206,20),[],None,1500,LAMPS,False))
    J.append(("sides",[p for p in PARTS],(222,40),[],None,1300,PTS["sides"],False)); J.append(("top",PARTS,(180.01,89),[],None,1300,{},False))
    J.append(("back",PARTS,(-40,30),[],None,1300,{},False)); J.append(("right",PARTS,(130,30),[],None,1300,{},False))
    seen=set()
    for p in PARTS:
        if p["inv"] in seen: continue
        seen.add(p["inv"]); J.append(("i_"+p["inv"].replace(" ","_").replace(",",""),[dict(copy.deepcopy(p),empty=True)],(-137,32),[],None,420,{},False))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time(); only=sys.argv[1:]; J=[j for j in jobs() if not only or j[0] in only]
    f=os.path.join(OUT,"meta.json"); meta=json.load(open(f)) if only and os.path.exists(f) else {}
    J.sort(key=lambda j:-j[5]*len(j[1]))
    with ProcessPoolExecutor(max(2,min(10,(os.cpu_count() or 4)-4))) as ex:
        for n,m in ex.map(job,J): meta[n]=m
    json.dump(meta,open(f,"w")); print(len(J),"pictures in",round(time.time()-t),"s")
