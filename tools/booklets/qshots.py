import os,json,copy,time
from concurrent.futures import ProcessPoolExecutor
from car import S,P,BLK
from quiz import PARTS
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"qshots")
V=(-64,44)
L={"l1":(3,0,7.5),"l2":(13,0,7.5)}
PTS={1:{},2:{"usb":(4,2,4.6),"minus":(8,0,4.5),"plus":(8,3.5,6.5)},3:{"green":(2,0,4.5),"red":(14,0,4.5),"gap":(1,2,3)},4:{"gold":(11.5,3.5,9.4),"skip1":(.5,3.5,6.5),"skip2":(15.5,3.5,6.5)},
 5:{"p1":(1.5,.5,9.5),"p2":(14.5,.5,9.5)},6:{"r":(9.5,3.5,12.4),"k":(9.5,.5,12.4)},7:{"b1":(1.5,2,13.5),"b2":(14.5,2,13.5),"m":(8,2,9.4)},8:L,"cover":L,"play":{**L,"p1":(0,2,4.5),"p2":(16,2,4.5),"m":(8,1.6,9.4)}}
def lit(ps,who):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p.get("who") in who: p["lit"]=True
    return ps
def job(a):
    from render import render,Cam
    name,ps,v,new,frame,w,pts=a; ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==BLK: p["color"]="#41454F"
    im,pj=render(ps,Cam(*v),w,new,frame=frame); im.save(os.path.join(OUT,name+".png"))
    return name,{"size":im.size,"pts":{k:pj((q[0]*S,q[1]*S,q[2]*P)) for k,q in pts.items()}}
def jobs():
    J=[]
    for n in range(1,9):
        ps=[p for p in PARTS if p["step"]<=n]; new=[i for i,p in enumerate(ps) if p["step"]==n]
        J.append((f"s{n:02d}",lit(ps,(1,2)) if n==8 else ps,V,new,PARTS,1300,PTS[n]))
    J.append(("cover",lit(PARTS,(1,)),(-70,34),[],None,2000,PTS["cover"])); J.append(("play",lit(PARTS,(1,)),(-90,42),[],None,1700,PTS["play"]))
    seen=set()
    for p in PARTS:
        if p["inv"] not in seen: seen.add(p["inv"]); J.append(("i_"+p["inv"].replace(" ","_"),[p],(-52,32),[],None,420,{}))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time()
    with ProcessPoolExecutor(max(2,min(6,(os.cpu_count() or 4)-2))) as ex: meta=dict(ex.map(job,jobs()))
    json.dump(meta,open(os.path.join(OUT,"meta.json"),"w")); print(len(meta),"pictures",round(time.time()-t),"s")
