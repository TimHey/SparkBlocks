import os,json,copy,time
from concurrent.futures import ProcessPoolExecutor
from car import S,P,BLK,PARTS as CAR
from traffic import PARTS
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"tshots")
V=(-62,40); HI=(-62,52)
G=(3,0,4.5); R=(3,0,10.5)
PTS={1:{"hole":(0,2,2.5),"minus":(1,.4,3.5),"plus":(1,3.5,3.5)},2:{},3:{"b":(6,.5,4),"w":(6,3.5,3.4)},4:{"p":(4.5,.5,6.4),"w":(3,3.5,6.4)},5:{"w":(7.5,2,6.4)},6:{"g":G,"b":(6,.5,4)},
 7:{"bw":(1.5,2.4,9.4),"bb":(3.5,.5,9.4),"rw":(4.5,3.5,9.4)},8:{"r":(2,0,10.5),"w":(4.5,3.5,12.4)},9:{"b":(4.5,2,16),"t":(3,1.2,13)},10:{"r":R,"b":(4.5,2,16)},"play":{"g":G,"r":R,"bg":(6,.5,4),"br":(4.5,2,16)}}
def lit(ps,who):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p.get("who") and p["who"] in who: p["lit"]=True
    return ps
def job(a):
    from render import render,Cam
    name,ps,v,new,frame,w,pts=a; ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==BLK and p["kind"]!="axle": p["color"]="#41454F"
    im,pj=render(ps,Cam(*v),w,new,frame=frame); im.save(os.path.join(OUT,name+".png"))
    return name,{"size":im.size,"pts":{k:pj((q[0]*S,q[1]*S,q[2]*P)) for k,q in pts.items()}}
def jobs():
    J=[]
    for n in range(1,11):
        ps=[p for p in PARTS if p["step"]<=n]; new=[i for i,p in enumerate(ps) if p["step"]==n]
        if n==6: ps=lit(ps,"g")
        if n==10: ps=lit(ps,"r")
        J.append((f"s{n:02d}",ps,HI if n in (3,4,5,7,8) else V,new,PARTS,1300,PTS[n]))
    J.append(("play",lit(PARTS,"r"),V,[],None,1500,PTS["play"]))
    # both models together: the light stands beside the road, on the car's right, a little ahead
    ox,oy,oz=-9,11,-.95; t=lit(PARTS,"g")
    for p in t:
        p["x"]+=ox; p["y"]+=oy; p["z"]+=oz
        for k in ("plus","minus"):
            if k in p: p[k]=(p[k][0]+ox,p[k][1]+oy)
    c=[copy.deepcopy(p) for p in CAR if not p.get("bench")]
    for p in c:
        if p["kind"]=="led": p["lit"]=True
    J.append(("cover",c+t,(-128,30),[],None,2000,{"g":(3+ox,oy,4.5+oz),"l":(1,.5,10.5),"r":(1,3.5,10.5)}))
    seen=set()
    for p in PARTS:
        if p["inv"] not in seen: seen.add(p["inv"]); J.append(("i_"+p["inv"].replace(" ","_"),[p],(-52,32),[],None,420,{}))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time()
    with ProcessPoolExecutor(max(2,min(6,(os.cpu_count() or 4)-2))) as ex: meta=dict(ex.map(job,jobs()))
    json.dump(meta,open(os.path.join(OUT,"meta.json"),"w")); print(len(meta),"pictures",round(time.time()-t),"s")
