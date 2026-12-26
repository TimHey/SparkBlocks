"""Renders every picture the police car booklet needs, in parallel. Same helpers as shots.py."""
import sys, os, json, copy, time
from concurrent.futures import ProcessPoolExecutor
from car import S, P, BLK
from police import PARTS, LAST
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"pshots"); NB="#41454F"
def prep(ps):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==BLK and p["kind"]!="axle": p["color"]=NB
    return ps
CAR=[p for p in PARTS if not p.get("bench")]
HIGH=(137,50); RHIGH=(43,48); LHIGH=(222,48); LREAR=(-43,44)
VIEW={1:HIGH,2:HIGH,3:(137,44),4:LREAR,5:RHIGH,6:RHIGH,7:(137,32),8:(137,32),9:(43,46),10:HIGH,11:HIGH,12:HIGH,13:HIGH,14:HIGH,15:HIGH,16:(150,36),
      17:RHIGH,18:RHIGH,19:RHIGH,20:RHIGH,21:RHIGH,22:LREAR,23:(40,34),24:(-38,46),25:(222,42),26:(-100,14)}
mm=lambda x,y,z:(x*S,y*S,z*P)
PTS={1:{"front":(0,2,0)},2:{"a":(1.5,2,0),"b":(6.5,2,0),"c":(12.5,2,0)},
 3:{"usb":(0,2,4.5),"plus":(4,4,4.5)},4:{"shaft":(9,-1.4,6),"bush":(9,-.3,6.9),"gold":(8.5,3.5,9.4)},
 7:{"a":(1,5,1.8),"b":(7,5,1.8),"c":(13,5,1.8)},
 9:{"npn":(3,2,7),"em":(2.5,.5,9.4),"base":(2.5,3.5,9.4)},10:{"sw":(6,3.5,9.8),"bw":(6,.5,9.4)},
 11:{"r":(3.5,4,10.5),"bw":(3.5,.5,12.4)},12:{"rp":(.5,3.5,12.4),"lp":(.5,.5,12.4)},
 13:{"red":(.5,2,12.3),"black":(1.5,2.5,12.3)},14:{"sensor":(2.5,2,15.6),"red":(4,3.5,15.4)},15:{"red":(2,3.5,18.4)},
 16:{"sensor":(2.5,2,15.6),"sw":(6,3.5,9.8),"l":(0,.5,10.5),"r":(0,3.5,10.5)},
 17:{"eye":(8.5,2.5,14),"plus":(8.5,3.5,12.4)},18:{"sw":(9.5,2,12.8)},
 19:{"plus":(10.5,3.5,12.4),"spk":(12.5,3.5,12.4),"siren":(11,2,12.3)},20:{"a":(12,3.5,15.3),"b":(12,.5,15.3)},
 21:{"red":(9.5,3.5,15.4),"b1":(8,.5,15.4),"b2":(10,.5,15.4)},22:{"plus":(8.5,3.5,21.3),"black":(9.5,.5,18.4),"red":(10.5,3.5,18.4)},
 23:{"roof":(8.5,2,21),"spk":(14.2,2,14.8),"sw":(9.5,2,12.8)},24:{"shaft":(9,-1.5,6),"sw":(9.5,2,12.8)},
 25:{"glass":(4.5,2,17.5),"driver":(6,1,15.4),"blue":(2,.5,18.2),"wall":(3.5,2,18.2)},26:{"shaft":(9,-.4,6.9),"front":(1,-1,1.8),"mid":(7,-1,1.8)},
 "sides":{"front":(0,2,7.5),"right":(4.5,4,4.5),"back":(16,2,10.5)}}
LAMPS={"l":(0,.5,10.5),"r":(0,3.5,10.5),"roof":(8.5,2,20)}; PTS["cover"]=PTS["drive"]=PTS["dark"]=LAMPS
def job(a):
    name,ps,view,new,frame,w,pts,glow=a
    from render import render,Cam
    im,pj=render(prep(ps),Cam(*view),w,new,frame=prep(frame) if frame else None,glow=glow); im.save(os.path.join(OUT,name+".png"))
    return name,{"size":im.size,"pts":{k:pj(mm(*v)) for k,v in pts.items()}}
def lit(ps,heads=False,roof=False,engine=False,sw=False):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["kind"]=="led" and heads or p["kind"]=="rainbow" and roof: p["lit"]=True
        if p["kind"]=="switch": p["on"]=sw if p["sid"]=="lights" else engine
    return ps
def jobs():
    J=[]
    for n in range(1,LAST+1):
        ps=[p for p in PARTS if p["step"]<=n and (n<=6 or not p.get("bench"))]; new=[i for i,p in enumerate(ps) if p["step"]==n]
        if n<=6: fr=[p for p in PARTS if p["step"]<=6]
        elif 9<=n<=15: fr=[p for p in CAR if p["step"]<=15 and p["kind"]!="beam" and p["x"]+p["dx"]<=10]
        else: fr=[p for p in CAR if p["step"]<=max(n,22)]
        if n==16: ps=lit(ps,heads=True,sw=True)
        if n==23: ps=lit(ps,roof=True)
        if n==24: ps=lit(ps,roof=True,engine=True)
        J.append((f"s{n:02d}",ps,VIEW[n],new,fr,1300,PTS.get(n,{}),True))
    J.append(("cover",lit(CAR,True,True,True,True),(143,30),[],None,2000,LAMPS,False)); J.append(("drive",lit(CAR,False,True,True,True),(150,28),[],None,1500,LAMPS,False))
    J.append(("dark",lit(CAR,True,True,True,True),(150,28),[],None,1500,LAMPS,False)); J.append(("sides",CAR,(137,40),[],None,1300,PTS["sides"],False))
    J.append(("back",CAR,(35,34),[],None,1200,{},False)); J.append(("left",CAR,(222,34),[],None,1200,{},False))
    seen=set()
    for p in PARTS:
        if p["inv"] in seen: continue
        seen.add(p["inv"]); q=copy.deepcopy(p)
        if q["kind"]=="band": q["icon"]=True
        q.pop("flip",None); J.append(("i_"+p["inv"].replace(" ","_").replace(",",""),[q],(43,32) if q["kind"] in("motor","npn") else (137,32),[],None,420,{},False))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time(); only=sys.argv[1:]; J=[j for j in jobs() if not only or j[0] in only]
    f=os.path.join(OUT,"meta.json"); meta=json.load(open(f)) if only and os.path.exists(f) else {}
    J.sort(key=lambda j:-j[5]*len(j[1]))
    with ProcessPoolExecutor(max(2,min(10,(os.cpu_count() or 4)-4))) as ex:
        for n,m in ex.map(job,J): meta[n]=m
    json.dump(meta,open(f,"w")); print(len(J),"pictures in",round(time.time()-t),"s")
