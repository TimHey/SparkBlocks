import itertools, collections, sys
from rover import *
bad=[]; body=[p for p in PARTS if p["dx"] and p["dz"]]
cells=lambda p:{(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
rov=[p for p in body if not p.get("ctl")]; ctl=[p for p in body if p.get("ctl")]
for name,G in (("rover",rov),("controller",ctl)):
    for a,b in itertools.combinations(G,2):
        if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: bad.append(f"overlap {a['inv']}/{b['inv']}")
    for i,p in enumerate(G):
        n=sum(len(cells(p)&cells(q)) for q in G[:i] if q["z"]+q["dz"]==p["z"])
        print(p["step"],p["inv"],"on table" if p["z"]==0 else f"{n}/{p['dx']*p['dy']} studs")
        if p["z"] and not n: bad.append("no support "+p["inv"])
    adj=collections.defaultdict(set)
    for (i,a),(j,b) in itertools.permutations(enumerate(G),2):
        if a["z"]+a["dz"]==b["z"] and cells(a)&cells(b): adj[i].add(j); adj[j].add(i)
    seen={0}; q=[0]
    while q:
        for n in adj[q.pop()]-seen: seen.add(n); q.append(n)
    if len(seen)!=len(G): bad.append(name+" not one piece")
cnt=collections.Counter(p["inv"] for p in PARTS); cnt["Jumper wire"]=3
for k,n in cnt.items():
    if n>TOTAL[k]: bad.append(f"need {n} {k}, have {TOTAL[k]}")
print("parts",sum(cnt.values()))
# boxes in mm: wheels, axle, plugs (plug: 16 mm long, 3 mm square) against bricks
def hit(b,G,skip=()):
    x0,x1,y0,y1,z0,z1=b; r=[]
    for p in G:
        if p["inv"] in skip: continue
        X0,X1,Y0,Y1,Z0,Z1=p["x"]*8,(p["x"]+p["dx"])*8,p["y"]*8,(p["y"]+p["dy"])*8,p["z"]*3.2,(p["z"]+p["dz"])*3.2+(0 if p["kind"] in("slope1",) else 1.7)
        if x0<X1-.05 and X0<x1-.05 and y0<Y1-.05 and Y0<y1-.05 and z0<Z1-.05 and Z0<z1-.05: r.append(p["inv"])
    return r
for w in (p for p in PARTS if p["kind"]=="wheel"):
    c=w.get("zc",HOLE); r=R_TIRE if "zc" in w else R_WHEEL
    h=hit((w["x"]*8-r,w["x"]*8+r,w["y"]*8+.4,w["y"]*8+7.6,c-r,c+r),rov)
    if h: bad.append(f"wheel hits {h}")
h=hit((80-2.4,80+2.4,8,56,HOLE-2.4,HOLE+2.4),rov,("Green brick 1x4 with holes",)); bad+= [f"axle hits {h}"] if h else []
for n,(x,y,z) in {**SOCK,"A":(32,28,24)}.items():
    h=hit((x,x+20,y-1.5,y+1.5,z-1.5,z+1.5),rov); bad+=[f"plug {n} blocked by {h}"] if h else []
for n,(x,y,z) in {"A":(16,28,33.6),"B":(16,36,33.6),"C":(-8,4,14.4)}.items():
    h=hit((x-20,x,y-1.5,y+1.5,z-1.5,z+1.5),ctl); bad+=[f"controller plug {n} blocked by {h}"] if h else []
for b in (p for p in ctl if p["kind"]=="button"):
    y=(b["y"]+2)*8; h=hit((24,32,y-4,y+4,b["z"]*3.2+9.7,60),ctl,("Push button",)); bad+=[f"above button {h}"] if h else []
import math
tilt=math.degrees(math.atan(((HOLE-R_WHEEL)-(SHAFT-R_TIRE))/64)); print("tilt with 24 mm back and 30 mm front wheels:",round(tilt,1),"deg; clearance under motors",round(-GROUND,1),"mm")
# weight balance: a brick ~0.29 g per stud-plate unit/3, motor ~22 g (rough guesses); it only has to lie between the axles
m=mx=0
for p in rov:
    w=22 if p["kind"]=="motor" else p["dx"]*p["dy"]*p["dz"]*.1; m+=w; mx+=w*(p["x"]+p["dx"]/2)
print("balance point x =",round(mx/m,1),"(front axle 2, back axle 10)")
if not 2.3<mx/m<9: bad.append("tips over")
def solve(press,upto=99,swap=False,turned=False,wires=("A","B","C")):
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    gold=collections.defaultdict(list); M={}; hole={}
    for n,p in enumerate(p for p in body if p["step"]<=upto):
        k,x,y,z,c=p["kind"],p["x"],p["y"],p["z"],bool(p.get("ctl")); e=(x+p["dx"]-1,y+p["dy"]-1)
        def g(q):
            for zz in (z,z+p["dz"]): gold[c,q,zz].append((n,q))
            return (n,q)
        if k=="batteryr":
            yy=y+7 if turned else y; u(g((x,yy)),"+" if turned else "-"); u(g((x+3,yy)),"-" if turned else "+")
        elif k=="wire": u(g((x,y)),g(e))
        elif k=="button":
            a,b=g((x,y)),g(e)
            if p["bid"] in press: u(a,b)
        elif k=="stw":
            q=p["gold"]
            if turned and c and p["wid"]=="C": q=(0,7)          # the fix on page 12 also moves this block to the gold corner
            hole[c,p["wid"]]=g(q)
        elif k=="motor":
            ty=y+3 if p.get("flip") else y; M[p["mid"]]=(g((x,ty)),g((x+1,ty)))     # (front stud, back stud)
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    if upto>=13:
        F,B=M["R"]
        if swap: F,B=B,F
        for w,r in (("A",hole[0,"A"]),("B",B),("C",F)):
            if w in wires: u(r,hole[1,w])
    if f("+")==f("-"): bad.append(f"SHORT step {upto} {press} swap={swap} turned={turned} wires={wires}")
    v=lambda t:"+" if f(t)==f("+") else "-" if f(t)==f("-") else "."
    r={k:v(b)+v(a) for k,(a,b) in M.items()}
    return {k:"forward" if s=="+-" else "backward" if s=="-+" else "same path" if s in("+.",".+","-.",".-") else "off" for k,s in r.items()}
st=[(),("blue",),("red",),("blue","red")]
for sw,tu in itertools.product((0,1),(0,1)):
    for pr in st:
        r=solve(pr,swap=sw,turned=tu); print("plugs swapped" if sw else "plugs right  ","battery turned" if tu else "battery normal","pressed",pr or "-",r)
        if not sw:
            d="backward" if tu else "forward"; want={"L":d if "blue" in pr else None,"R":d if "red" in pr else None}
            for k,w in want.items():
                if (w and r[k]!=w) or (not w and r[k] in("forward","backward")): bad.append(f"wrong motion {pr} {r}")
        for s in range(10,14): solve(pr,s,sw,tu)
        for k in range(1,3):
            for ws in itertools.combinations("ABC",k): solve(pr,99,sw,tu,ws)
print("RESULT",bad or "ALL CHECKS PASS"); sys.exit(bool(bad))
