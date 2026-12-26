"""Renders every picture the booklet needs, in parallel. Saves PNG + projected label points."""
import sys, os, json, copy, time
from concurrent.futures import ProcessPoolExecutor
import car
from car import PARTS, S, P, part, BLK
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"shots")
NB="#41454F"
def prep(ps):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==car.BLK and p["kind"]!="axle": p["color"]=NB
    return ps
def upto(n,bench=None):
    b = n<=4 if bench is None else bench
    return [p for p in PARTS if p["step"]<=n and (b or not p.get("bench"))]
HIGH=(137,52); RHIGH=(43,52); LHIGH=(222,50)
CAR=[p for p in PARTS if not p.get("bench")]
STEP_VIEW={1:HIGH,2:HIGH,3:(137,42),4:(43,38),5:(137,32),6:(137,32),7:(137,38),8:(137,42),9:RHIGH,10:(137,38),11:(137,38),12:HIGH,13:HIGH,14:(150,32),
           15:(43,42),16:(43,42),17:(43,42),18:(62,26),19:(62,46),20:(100,14)}
mm=lambda x,y,z:(x*S,y*S,z*P)
# label anchor points in studs/studs/plates
PTS={1:{"front":(0,2,0),"beam":(5,3.5,3)},
 3:{"usb":(0,2,4.5),"gap":(9,3.5,3),"plus":(4,4,4.5)},
 4:{"shaft":(9,5.4,6),"holes":(10,.8,7.4),"gold":(8.5,.5,9.4),"bush":(9,4.3,6.9)},
 5:{"a1":(1,5,1.8),"a2":(7,5,1.8)},
 7:{"x":(2,4,7.5),"green":(0,2,7.5)},
 9:{"red":(7,3.5,9.4),"black":(7,.5,9.4)},
 10:{"rplus":(2.5,3.5,12.4),"lplus":(1.5,.5,12.4),"rlight":(1,3.5,10.5)},
 12:{"sw":(5,3.5,12.8),"bw":(5,.5,12.4)},
 13:{"red":(3,3.5,15.4),"black":(3,.5,15.4),"front":(0,2,7.5),"right":(4.5,4,4.5),"back":(9.5,1.5,9.3)},
 14:{"sw":(5,3.5,13),"l":(1,.5,10.5),"r":(1,3.5,10.5)},
 15:{"eye":(8.5,2.5,14.5),"plus":(8.5,3.5,12.4)},
 16:{"sw":(9.5,2,12.6)},17:{"red":(9,3.5,15.4)},
 18:{"sw":(9.5,2,13),"shaft":(9,5.6,6),"l":(1,.5,10.5),"r":(1,3.5,10.5)},19:{"glass":(3.8,2,16),"driver":(5,1,15.4),"seat":(5,2.5,12.3)},
 20:{"shaft":(9,4.4,6.9),"front":(1,5,1.8),"rear":(7,5,1.8)},
 "cover":{"l":(1,.5,10.5),"r":(1,3.5,10.5)}, "drive":{"l":(1,.5,10.5),"r":(1,3.5,10.5)}}
def job(a):
    name,ps,view,new,frame,w,pts,glow=a
    from render import render,Cam
    im,pj=render(prep(ps),Cam(*view),w,new,frame=prep(frame) if frame else None,glow=glow)
    im.save(os.path.join(OUT,name+".png"))
    return name,{"size":im.size,"pts":{k:pj(mm(*v)) for k,v in pts.items()}}
def lit(ps,engine=False):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["kind"]=="led": p["lit"]=True
        if p["kind"]=="switch" and (p["sid"]=="lights" or engine): p["on"]=True
    return ps
def jobs():
    J=[]
    for n,v in STEP_VIEW.items():
        ps=upto(n); new=[i for i,p in enumerate(ps) if p["step"]==n]
        fr=[p for p in PARTS if p["step"]<=4] if n<=4 else [p for p in CAR if p["step"]<=max(n,13) and p["kind"]!="band"] if n<20 else CAR
        if n in (14,18): ps=lit(ps,engine=n==18)
        J.append((f"s{n:02d}",ps,v,new,fr,1300,PTS.get(n,{}),True))
    full=lit(CAR,True)
    J.append(("cover",full,(143,30),[],None,2000,PTS["cover"],False)); J.append(("drive",full,(150,26),[],None,1500,PTS["drive"],False))
    J.append(("right",CAR,(90,8),[],None,1200,{},False)); J.append(("rear",CAR,(35,30),[],None,1200,{},False)); J.append(("left",CAR,(222,32),[],None,1200,{},False))
    # motor turned round
    fl=[p for p in CAR if not(p["inv"]=="Red wire 1x2" and p["x"]==8) and p["kind"]!="band" and p["kind"]!="bush"]+[part("wire","Black wire 1x2",8,0,12,2,1,3,BLK,17)]
    fl=copy.deepcopy(fl)
    for p in fl:
        if p["kind"]=="motor": p["flip"]=True
    J.append(("flip",fl,(-43,38),[i for i,p in enumerate(fl) if p["kind"]=="motor" or p["step"]==17],None,1200,{"shaft":(9,-1.4,6),"black":(9,.5,15.4)},True))
    seen=set()
    for p in PARTS:
        if p["inv"] in seen: continue
        seen.add(p["inv"]); q=copy.deepcopy(p)
        if q["kind"]=="axle": pass
        if q["kind"]=="band": q["icon"]=True
        key="i_"+p["inv"].replace(" ","_").replace(",","")
        v=(137,32)
        if q["kind"]=="motor": v=(43,32)
        J.append((key,[q],v,[],None,420,{},False))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time()
    only=sys.argv[1:]
    J=[j for j in jobs() if not only or j[0] in only]
    f=os.path.join(OUT,"meta.json"); meta=json.load(open(f)) if only and os.path.exists(f) else {}
    with ProcessPoolExecutor(max(2,min(6,(os.cpu_count() or 4)-2))) as ex:
        for n,m in ex.map(job,J): meta[n]=m
    json.dump(meta,open(f,"w")); print(len(J),"pictures in",round(time.time()-t),"s")
