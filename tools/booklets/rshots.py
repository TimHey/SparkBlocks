import os,json,copy,time
from concurrent.futures import ProcessPoolExecutor
from car import S,P,BLK
from rover import PARTS,CTL,moved,cables,SOCK
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"rshots")
V=(38,40); C=(24,46); ALL=(33,44)
ROV=[p for p in PARTS if not p.get("ctl")]; CT=[p for p in PARTS if p.get("ctl")]
def cc(x,y,z): return (x+CTL[0],y+CTL[1],z+CTL[2])
sk=lambda k:(SOCK[k][0]/8,SOCK[k][1]/8,SOCK[k][2]/3.2)
PTS={1:{"gold":(2.5,4,6.4),"sock":(3,6,4.8),"rod":(2,9,3)},2:{"w":(1.5,3.5,9.4),"g":(4,3.5,7.5)},3:{"e":(11,4,4)},4:{},5:{"f":(2,6.5,10.3)},6:{"w":(10,7,2)},7:{"w":(2.9,8.1,7.3)},8:{"b":(1.4,1.5,12),"r":(2,6.8,12)},
 9:{"gold":(3.5,.5,6.4),"plus":(4,.5,1.5),"usb":(2,8,1.5)},10:{"w":(1.5,2,9.4),"b":(4,4,4.5)},11:{"b":(3.5,2,10.5),"r":(3.5,6,10.5)},12:{"g":(2.5,4,12.4),"c":(-.5,.5,6.4)},
 13:{"A":(4.6,3.5,7.5),"B":(sk("B")[0]+.8,sk("B")[1],sk("B")[2]),"CA":cc(1.4,3.5,10.5),"CB":cc(1.4,4.5,10.5),"CC":cc(-1.6,.5,4.5)},
 14:{"r":cc(3.5,6,10),"w":(2,9,5)},15:{"b":cc(3.5,2,10),"w":(2,-.5,7)},16:{"b":cc(3.5,2,10),"r":cc(3.5,6,10)},"cover":{}}
def press(ps,ids):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p.get("bid") in ids: p["lit"]=True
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
    for n in range(1,13):
        G=ROV if n<9 else CT; ps=[p for p in G if p["step"]<=n]; new=[i for i,p in enumerate(ps) if p["step"]==n]
        J.append((f"s{n:02d}",ps,V if n<9 else C,new,G,1300,PTS[n]))
    full=moved(PARTS)+cables()
    for n,ids in ((13,()),(14,("red",)),(15,("blue",)),(16,("red","blue"))):
        J.append((f"s{n:02d}",press(full,ids),ALL,[len(full)-3,len(full)-2,len(full)-1] if n==13 else [],None,1700,PTS[n]))
    o=(17,-1,CTL[2]); J.append(("cover",moved(PARTS,o)+cables(o),(122,30),[],None,2000,{}))
    J.append(("top",moved(PARTS)+cables(),(0,89),[],None,900,{}))
    J.append(("plug",ROV+cables(),(58,24),[],[p for p in ROV if p.get("mid")=="R"]+[p for p in ROV if p["kind"]=="stw"]+[dict(PARTS[1],x=3,y=3,kind="brick",dx=2,dy=4)],1000,{"C":(3.9,SOCK["C"][1]/8,SOCK["C"][2]/3.2),"B":(3.9,SOCK["B"][1]/8,SOCK["B"][2]/3.2)}))
    J.append(("side",ROV,(90,2),[],None,900,{}))
    seen=set()
    for p in PARTS:
        if p["inv"] not in seen:
            seen.add(p["inv"]); q=copy.deepcopy(p); v=(52,32) if p["inv"] in("N20 motor","Stud-to-wire block") else (128,32)
            if p["inv"]=="N20 motor": q=copy.deepcopy(PARTS[1]); v=(38,32)
            J.append(("i_"+p["inv"].replace(" ","_").replace(",",""),[q],v,[],None,420,{}))
    from car import part,DGRY
    J.append(("i_Gray_brick_1x1",[part("brick","Gray brick 1x1",0,0,0,1,1,3,DGRY,0)],(128,32),[],None,420,{}))
    k=cables()[1]; k["a"]=(0,0,0); k["b"]=(70,0,0); k["up"]=26; J.append(("i_Jumper_wire",[k],(80,20),[],None,420,{}))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time()
    with ProcessPoolExecutor(max(2,min(6,(os.cpu_count() or 4)-2))) as ex: meta=dict(ex.map(job,jobs()))
    json.dump(meta,open(os.path.join(OUT,"meta.json"),"w")); print(len(meta),"pictures",round(time.time()-t),"s")
