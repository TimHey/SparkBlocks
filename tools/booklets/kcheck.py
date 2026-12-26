"""Checks the tank: fit, support, stock, wiring in every state of both levels, likely mistakes, tracks, balance, remote's view."""
import itertools, math, collections, copy, sys
from tank import *
bad=[]
def fail(m): bad.append(m); print("FAIL",m)
solid=lambda ps:[p for p in ps if p["dx"] and p["dy"] and p["dz"]]
cells=lambda p:{(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
assert [p["step"] for p in PARTS]==sorted(p["step"] for p in PARTS),"parts must be listed in step order"
# 1 fit, support and one piece, for the finished level 1 tank, the level 2 tank and the controller
def fit(name,G):
    for a,b in itertools.combinations(G,2):
        if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: fail(f"{name}: overlap {a['inv']} {a['x'],a['y'],a['z']} / {b['inv']} {b['x'],b['y'],b['z']}")
    for i,p in enumerate(G):
        n=p["dx"]*p["dy"]; lo=sum(len(cells(p)&cells(q)) for q in G[:i] if q["z"]+q["dz"]==p["z"]); up=sum(len(cells(p)&cells(q)) for q in G[:i] if p["z"]+p["dz"]==q["z"])
        if name=="tank" or p["step"]>18: print(f"  {name} step {p['step']:2d} {p['inv']:28s}{lo}/{n} below, {up}/{n} above")
        if i and p["z"]>1 and lo+up<1 or (name=="tank" and p["kind"]=="motor" and up<4): fail(f"{name}: nothing holds {p['inv']} {p['x'],p['y'],p['z']}")
    seen={0}; q=[0]
    while q:
        a=G[q.pop()]
        for j,b in enumerate(G):
            if j not in seen and cells(a)&cells(b) and (a["z"]+a["dz"]==b["z"] or b["z"]+b["dz"]==a["z"]): seen.add(j); q.append(j)
    if len(seen)!=len(G): fail(f"{name}: loose {[G[i]['inv'] for i in range(len(G)) if i not in seen]}")
fit("tank",solid(at(18))); fit("level 2 tank",solid(at(24,False))); fit("controller",solid(at(24,True)))
# 2 stock: a part used again on the controller counts once
cnt=collections.Counter(p["inv"] for p in PARTS if not p.get("again")); cnt["Jumper wire"]=4
for k,n in cnt.items():
    if n>STOCK[k]: fail(f"need {n} {k}, have {STOCK[k]}")
print("parts used:",sum(cnt.values()),dict(cnt))
# 3 moving parts and plugs against solid bricks, in mm
def hits(b,G):
    x0,x1,y0,y1,z0,z1=b; r=[]
    for p in G:
        X=(p["x"]*S,(p["x"]+p["dx"])*S,p["y"]*S,(p["y"]+p["dy"])*S,p["z"]*P,(p["z"]+p["dz"])*P+(0 if p["kind"] in("tile","slope1") else 1.7))
        if x0<X[1]-.05 and X[0]<x1-.05 and y0<X[3]-.05 and X[2]<y1-.05 and z0<X[5]-.05 and X[4]<z1-.05: r.append(p["inv"])
    return r
T1,T2,TC=solid(at(18)),solid(at(24,False)),solid(at(24,True))
for w in (p for p in PARTS if p["kind"]=="wheel"):
    h=hits((w["x"]*S-R_BAND,w["x"]*S+R_BAND,w["y"]*S+.4,w["y"]*S+7.6,w["zc"]-R_BAND,w["zc"]+R_BAND),T1)
    if h: fail(f"wheel or track hits {h}")
    if not(any(abs(w["x"]-p["x"])<.1 and p["kind"]=="apin" and (p["side"]==w["side"]) for p in PARTS) or w["x"]==2): fail("wheel on nothing")
for a in (p for p in PARTS if p["kind"]=="apin"):
    b=[q for q in T1 if q["kind"]=="beam" and q["z"]==1 and q["y"]==(0 if a["side"]<0 else 7)][0]
    if not b["x"]<a["x"]<b["x"]+b["dx"]: fail("no hole for pin")
    print("  pin in hole",a["x"]-b["x"],"from the front,",b["x"]+b["dx"]-a["x"],"from the back")
for n,(x,y,z) in SOCK.items():                       # 16 mm plug, then the wire has to bend down
    h=hits((x,x+16,y-1.5,y+1.5,z-1.5,z+1.5),T2); print("  plug",n,"blocked by",h or "nothing")
    if h: fail(f"plug {n} blocked by {h}")
for n,(x,y,z) in {"port +":PORT["+"],"port -":PORT["-"],"left motor block":LSTW}.items():
    h=hits((x,x+16,y-1.5,y+1.5,z-1.5,z+1.5),T2)
    if h: fail(f"plug {n} blocked by {h}")
for n,(x,y,z) in CSTW.items():
    h=hits((x-16,x,y-1.5,y+1.5,z-1.5,z+1.5),TC)
    if h: fail(f"controller plug {n} blocked by {h}")
gun=(18*P+5.8); h=hits((-1.4*S,3*S-.1,32-3.7,32+3.7,gun-3.7,gun+3.7),T1); print("  gun hits",h or "nothing"); bad+=[f"gun hits {h}"] if h else []
print("  room between switch knob and gun:",round(gun-2.4-(15*P+4),1),"mm")
if gun-2.4-(15*P+4)<8: fail("no room for a finger at the switch")
for b in (p for p in TC if p["kind"]=="button"):
    if any(q["z"]>=7 and (1,b["y"]+j) in cells(q) for q in TC for j in (1,2)): fail("button covered")
# 4 tracks
def hull(cs,n=1440): return sum(max(x*math.cos(a)+z*math.sin(a)+r for x,z,r in cs)*2*math.pi/n for a in (2*math.pi*i/n for i in range(n)))
fl=hull([(16,5.8,11),(56,5.8,11),(8,9*P+9.6,2.9)]); cv=2*112+2*math.pi*2.9; tr=hull(CS)
print(f"band path: tank {tr:.0f} mm, Parade Float {fl:.0f} mm, Conveyor {cv:.0f} mm"); bad+=["band stretched past the official builds"] if tr>cv else []
ground=min(SHAFT,HOLE)-R_BAND; print("gap under the motors:",round(-ground,1),"mm; wheel height difference:",round(SHAFT-HOLE,1),"mm")
m=mx=0
for p in T1:
    w={"motor":22,"battery":45}.get(p["kind"],p["dx"]*p["dy"]*p["dz"]*.1); m+=w; mx+=w*(p["x"]+p["dx"]/2)
print(f"balance point x={mx/m:.1f} (front wheels 2, middle 6, back 10), about {m:.0f} g, guessed weights"); bad+=["tips over"] if not 3<mx/m<9.5 else []
L_,W_=64,72; print(f"one-track turn: push has {W_/2/(L_/4):.1f}x the drag of skidding (rough, same grip everywhere)")
# 5 wiring. A gold stud conducts top to bottom; blocks join only where two gold studs meet.
def solve(ps,remote=0,switch=0,press=(),wires=(),sockswap=0,portswap=0,turned=()):
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    gold=collections.defaultdict(list); M={}; H={}; rin=None
    for n,p in enumerate(solid(ps)):
        k,x,y,z,c=p["kind"],p["x"],p["y"],p["z"],bool(p.get("ctl")); X,Y=x+p["dx"]-1,y+p["dy"]-1; tr=k in turned
        def g(q):
            for zz in (z,z+p["dz"]): gold[c,q,zz].append((n,q))
            return (n,q)
        if k=="battery": u(g((x,y) if not tr else (X,Y)),"+"); u(g((x,Y) if not tr else (X,y)),"-")
        elif k=="wire": u(g((x,y)),g((X,Y)))
        elif k=="switch":
            a,b=g((x,y)),g((X,Y))
            if switch: u(a,b)
        elif k=="button":
            a,b=g((x,y)),g((X,Y))
            if p["bid"] in press: u(a,b)
        elif k=="motor": yy=y+3 if p.get("flip") else y; M[p["mid"]]=(g((x+1,yy)),g((x,yy)))      # (back stud, front stud): + - is forward
        elif k=="remote":
            i,o,a,b=(X,x,y,Y) if not tr else (x,X,Y,y); ip,im,op,om=g((i,a)),g((i,b)),g((o,a)),g((o,b)); u(im,om); rin=(ip,im)
            if remote: u(ip,op)
        elif k=="stw": H[p["wid"]]=g(p["gold"] if "stw" not in turned or c else (5,3))
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    pp,pm=("+","-") if not portswap else ("-","+"); b,fr=M.get("R",(None,None))
    if sockswap: b,fr=fr,b
    for w in wires: u(*{"-":(pm,fr),"l":(H.get("l","x"),b),"r":(H.get("r","y"),H.get("L","z")),"c":(pp,H.get("c","w"))}[w])
    v=lambda t:"+" if f(t)==f("+") else "-" if f(t)==f("-") else "."
    r={k:v(a)+v(b) for k,(a,b) in M.items()}; word={"+-":"forward","-+":"BACKWARD"}
    r={k:word.get(s,"stop") for k,s in r.items()}
    return dict(short=f("+")==f("-"),rin=v(rin[0])+v(rin[1]) if rin else "",**r)
print("LEVEL 1, remote")
for sw,re in itertools.product((0,1),(0,1)):
    s=solve(at(18),re,sw); print(f"  switch {sw} remote {re}: left {s['L']}, right {s['R']}")
    if s["short"] or s["L"]!=("forward" if re else "stop") or s["R"]!=("forward" if sw else "stop") or s["rin"]!="+-": fail("level 1 wiring wrong")
print("LEVEL 2, two buttons")
ALL="-lrc"; PR=[(),("left",),("right",),("left","right")]
for ss,ps in itertools.product((0,1),(0,1)):
    for pr in PR:
        s=solve(at(24),press=pr,wires=ALL,sockswap=ss,portswap=ps); print("  motor plugs","swapped" if ss else "right  ","| battery plugs","swapped" if ps else "right  ","|",pr or "-","-> left",s["L"],"right",s["R"])
        if s["short"]: fail("level 2 short")
        d="BACKWARD" if ps else "forward"
        if not ss and (s["R"],s["L"])!=(d if "left" in pr else "stop",d if "right" in pr else "stop"): fail("level 2 wiring wrong")
# 6 no short after any step, in any state, with any half-finished set of plugs
n=0
for st in range(1,LAST+1):
    for re,sw,pr in itertools.product((0,1),(0,1),PR):
        for k in range(5 if st>=22 else 1):
            for ws in itertools.combinations(ALL,k):
                for ss,ps in itertools.product((0,1),(0,1)) if ws else ((0,0),):
                    n+=1
                    if solve(at(st),re,sw,pr,ws,ss,ps)["short"]: fail(f"short after step {st} remote {re} switch {sw} {pr} {ws} {ss}{ps}")
print(n,"half-built and finished states tried")
# 7 likely mistakes
KEEP=[p for p in PARTS if p["step"]<=18]
def mistake(name,ps,**o):
    r=[solve(ps,re,sw,**o) for re,sw in itertools.product((0,1),(0,1))]; s=any(x["short"] for x in r); print(f"  mistake: {name:44s} short circuit: {'YES' if s else 'no'}"); return s
B=[mistake("remote block turned around",at(18),turned=("remote",)),mistake("battery turned around",at(18),turned=("battery",)),
   mistake("remote and battery turned around",at(18),turned=("remote","battery"))]
lv2=[p for p in PARTS if not p.get("off")]
for nm,o in (("green block turned around on the tank",dict(turned=("stw",))),):
    s=any(solve(lv2,press=pr,wires=ws,sockswap=ss,portswap=ps,**o)["short"] for pr in PR for k in range(5) for ws in itertools.combinations(ALL,k) for ss in (0,1) for ps in (0,1)); print(f"  mistake: {nm:44s} short circuit: {'YES' if s else 'no'}"); B.append(s)
s=[(pr,ss,ps) for pr in PR for ss in (0,1) for ps in (0,1) if solve(KEEP+[p for p in PARTS if p.get("ctl")],0,0,pr,("-","l","c"),ss,ps)["short"]]
print("  mistake: remote block left on, wires plugged in       short circuit:","YES when "+str(s) if s else "no"); LEFTON=bool(s)
if any(B): fail("a likely mistake shorts the battery")
print("  NOTE: booklet must say to take the remote block off first" if LEFTON else "")
# 8 the remote's eye looks to the back, 13.3 plates up, along y=3
ez,ex=13.3*P,4.5*S; steep=max([0]+[math.degrees(math.atan2((p["z"]+p["dz"])*P+1.7-ez,p["x"]*S-ex)) for p in T1 if p["x"]>=5 and p["y"]<=3<p["y"]+p["dy"] and p["kind"]!="remote"]); print(f"remote's eye: clear view to the back from {steep:.0f} degrees up"); bad+=["eye blocked"] if steep>15 else []
print("size mm: long",round((13+1.4)*S),"wide",10*S,"tall",round(22*P-ground))
print("RESULT",bad or "ALL CHECKS PASS"); sys.exit(bool(bad))
