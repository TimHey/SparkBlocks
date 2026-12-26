"""Checks the police car: overlaps, support, one piece, stock, wiring in every state, likely mistakes, sensor view, belt."""
import itertools, math, collections, copy, sys
from police import PARTS, STOCK, LAST
from car import S, P
ok=True
def fail(m):
    global ok; ok=False; print("FAIL",m)
body=[p for p in PARTS if p["dx"] and p["dy"] and p["dz"]]
def cells(p): return {(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
assert [p["step"] for p in PARTS]==sorted(p["step"] for p in PARTS),"parts must be listed in step order"
# 1 fit
for a,b in itertools.combinations(body,2):
    if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: fail(f"overlap {a['inv']} {a['x'],a['y'],a['z']} / {b['inv']} {b['x'],b['y'],b['z']}")
extra=[("speaker cone",12,0,12,4,4,3),("remote eye",8,2,12,1,1,2.2)]+[("switch knob",5,3,9,2,1,1.3),("switch knob",9,1,12,1,2,1.3),("sensor bump",2,1,15,1,2,1)]
for n,x,y,z,dx,dy,dz in extra:
    c={(x+i,y+j) for i in range(dx) for j in range(dy)}
    if n=="speaker cone": c-={(12,0),(12,3)}
    for b in body:
        if c&cells(b) and z<b["z"]+b["dz"] and b["z"]<z+dz: fail(f"{n} hits {b['inv']}")
        if n in("switch knob","sensor bump") and c&cells(b) and b["z"]>=z: fail(f"{n} is covered by {b['inv']}")
for ax in (p for p in PARTS if p["kind"]=="axle"):
    for b in body:
        if b.get("bench") or b["kind"]=="beam" and b["z"]==0: continue
        zc=ax["z"]*P
        if b["z"]*P<zc+2.4 and (b["z"]+b["dz"])*P>zc-2.4 and b["x"]<ax["x"]+.3 and b["x"]+b["dx"]>ax["x"]-.3: fail(f"axle hits {b['inv']}")
W=[p for p in PARTS if p["kind"]=="wheel" and p["side"]<0]
for a,b in itertools.combinations(W,2):
    if abs(a["x"]-b["x"])*S<24.5: fail("wheels touch")
# 2 support as each part goes on
for i,p in enumerate(body):
    if p.get("bench"): continue
    lo=sum(len(cells(p)&cells(q)) for q in body[:i] if q["z"]+q["dz"]==p["z"] and q["kind"]!="tile")
    if p["z"]==0 and p["kind"]=="brickh": lo=max(lo,sum(len(cells(p)&cells(q)) for q in body if q["z"]==3))   # held by the block above
    n=p["dx"]*p["dy"]; print(f"  step {p['step']:2d} {p['inv']:28s}{lo}/{n}")
    if lo<1 or (n>=3 and lo<2): fail(f"weak support {p['inv']} {p['x'],p['y'],p['z']}")
real=[p for p in body if not p.get("bench")]; seen={0}; q=[0]
while q:
    i=q.pop(); a=real[i]
    for j,b in enumerate(real):
        if j not in seen and cells(a)&cells(b) and (a["z"]+a["dz"]==b["z"] or b["z"]+b["dz"]==a["z"]): seen.add(j); q.append(j)
if len(seen)!=len(real): fail(f"not one piece: {[real[i]['inv'] for i in range(len(real)) if i not in seen]}")
# 3 stock
cnt=collections.Counter(p["inv"] for p in PARTS)
for k,n in cnt.items():
    if n>STOCK[k]: fail(f"need {n} {k}, have {STOCK[k]}")
print("parts used:",sum(cnt.values()),dict(cnt))
# 4 wiring. A gold stud conducts top to bottom. Joints happen only where two gold studs meet.
def solve(parts,light,engine,remote,dark,cut=()):
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    gold=collections.defaultdict(list); L={}; pins={}; soft=[]
    for n,p in enumerate(parts):
        k=p["kind"]; x,y,z=p["x"],p["y"],p["z"]
        if not(p["dx"] and p["dy"] and p["dz"]) or p.get("bench"): continue
        X,Y,Z=x+p["dx"]-1,y+p["dy"]-1,z+p["dz"]
        def g(cx,cy):
            t=(n,cx,cy); f(t); gold[cx,cy,z].append(t); gold[cx,cy,Z].append(t); return t
        t180=p.get("turned")
        if k=="battery": u(g(7,0),"B-"); u(g(7,3),"B+")
        elif k=="wire": u(g(x,y),g(X,Y))
        elif k=="switch":
            a,b=g(x,y),g(X,Y)
            if light if p["sid"]=="lights" else engine: u(a,b)
        elif k in("led","rainbow"): L[k+str(p["plus"])]=(g(*p["plus"]),g(*p["minus"]))
        elif k=="motor": yy=y+3 if p.get("flip") else y; L["motor"]=(g(x+1,yy),g(x,yy))      # (plus, minus) to drive forward: BACK stud +, FRONT stud -, whichever side the rod is on (Parade Float; same as check.py, rcheck.py, kcheck.py)
        elif k=="stw": g(*(p["gold"] if not t180 else (x,y)))
        elif k=="npn":
            c=dict(E=(X,y),B=(X,Y),X=(x,y),C=(x,Y)) if not t180 else dict(E=(x,Y),B=(x,y),X=(X,Y),C=(X,y))
            q={m:g(*c[m]) for m in "EBXC"}; pins.update({"T"+m:v for m,v in q.items()})
            if dark: u(q["C"],q["E"])
        elif k=="ldr": pins["S1"],pins["S2"]=g(x,y),g(X,Y); soft.append(("sensor",pins["S1"],pins["S2"]))
        elif k=="resistor": pins["R1"],pins["R2"]=g(x,y),g(X,Y); soft.append(("resistor",pins["R1"],pins["R2"]))
        elif k=="siren":
            i,o=(x,X) if not t180 else (X,x); a,b=(Y,y) if not t180 else (y,Y)
            L["siren"]=(g(i,a),g(i,b)); pins["O1"],pins["O2"]=g(o,a),g(o,b)
        elif k=="speaker": pins["K1"],pins["K2"]=g(x,y),g(x,Y)
        elif k=="remote":
            i,o=(x,X) if not t180 else (X,x); a,b=(Y,y) if not t180 else (y,Y)
            ip,im,op,om=g(i,a),g(i,b),g(o,a),g(o,b); u(im,om); L["remote"]=(ip,im)
            if remote: u(ip,op)
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    v=lambda t:"+" if f(t)==f("B+") else "-" if f(t)==f("B-") else "."
    return dict(short=f("B+")==f("B-"),load={n:v(a)+v(b) for n,(a,b) in L.items()},pins={k:f(t) for k,t in pins.items()},sign={k:v(t) for k,t in pins.items()})
states=list(itertools.product((0,1),repeat=4))
for l,e,r,d in states:
    s=solve(PARTS,l,e,r,d); L=s["load"]; p=s["pins"]; g=s["sign"]
    print(f"light sw {l} engine sw {e} remote {r} dark {d}: {L}")
    if s["short"]: fail("short")
    heads=[L[k]=="+-" for k in L if k.startswith("led")]
    if heads!=[bool(l and d)]*2: fail("headlights wrong")
    if (L["rainbow(8, 3)"]=="+-")!=bool(r) or (L["siren"]=="+-")!=bool(r): fail("roof light or siren wrong")
    if (L["motor"]=="+-")!=bool(r and e): fail("motor wrong")
    if L["remote"]!="+-": fail("remote block has no power")
    if {p["O1"],p["O2"]}!={p["K1"],p["K2"]} or p["O1"]==p["O2"]: fail("speaker is not on the siren's outputs")
    for k in("O1","O2"):
        if g[k]!=".": fail("siren output touches the battery")
    if g["TE"]!="-" or p["TX"]!=p["TC"]: fail("transistor E or X pin wrong")
    if not d:
        if g["TB"]!=".": fail("transistor base tied straight to the battery")
        if g["TC"]!=".": fail("collector tied straight to the battery")
        if (p["R1"]!=p["TB"]) or g["R2"]!=("+" if l else "."): fail("resistor wrong")
        if p["S2"]!=p["TB"] or g["S1"]!="-": fail("photo sensor wrong")
    if "-+" in L.values(): fail("something is backwards")
for n in range(3,LAST+1):
    sub=[p for p in PARTS if p["step"]<=n]
    for st in states:
        s=solve(sub,*st)
        if s["short"]: fail(f"short after step {n}")
        if "-+" in s["load"].values(): fail(f"backwards after step {n}")
print("no short circuit after any step in any state" if ok else "see FAIL")
# what happens if a block goes on the wrong way round, or is left out
def variant(name,test,**ch):
    ps=copy.deepcopy(PARTS); n=0
    for p in ps:
        if test(p):
            n+=1; p.update({k:v(p) if callable(v) else v for k,v in ch.items()})
    assert n,name
    r=[solve(ps,*s) for s in states]; short=any(x["short"] for x in r); rev=sorted({k for x in r for k,v in x["load"].items() if v=="-+"})
    print(f"  mistake: {name:34s} short circuit: {'YES' if short else 'no'}   fed backwards: {rev or '-'}"); return short
swap=dict(plus=lambda p:p["_m"],minus=lambda p:p["_p"])
for p in PARTS:
    if "plus" in p: p["_p"],p["_m"]=p["plus"],p["minus"]
BAD=[variant("right headlight turned around",lambda p:p["kind"]=="led" and p["y"]==3,**swap),variant("left headlight turned around",lambda p:p["kind"]=="led" and p["y"]==0,**swap),
 variant("roof light turned around",lambda p:p["kind"]=="rainbow",**swap),variant("transistor turned around",lambda p:p["kind"]=="npn",turned=True),
 variant("siren turned around",lambda p:p["kind"]=="siren",turned=True),variant("remote block turned around",lambda p:p["kind"]=="remote",turned=True),
 variant("motor turned around",lambda p:p["kind"]=="motor",flip=lambda p:not p.get("flip")),
 variant("green block turned around",lambda p:p["kind"]=="stw",turned=True)]
# a wire of the chase circuit put on one stud too far forward or back, where it fits
for w in (p for p in PARTS if p["kind"]=="wire" and p["step"]>=20):
    for d in (-1,1):
        q={**w,"x":w["x"]+d}; rest=[p for p in PARTS if p["step"]<=w["step"] and p is not w]
        if any(cells(q)&cells(r) and q["z"]<r["z"]+r["dz"] and r["z"]<q["z"]+q["dz"] for r in rest if r["dx"] and r["dy"] and r["dz"]): continue
        bad=any(solve(rest+[q],*s)["short"] for s in states); BAD.append(bad); print(f"  mistake: {w['inv']} at {w['x'],w['y'],w['z']} moved {d:+d}: short circuit: {'YES' if bad else 'no'}")
if any(BAD): print("  NOTE: a mistake above can short the battery; the booklet must warn about it")
# 5 light level where the headlights switch: sensor resistance above R*Vbe/(V-Vbe)
for V in (3.4,3.7,4.2):
    print(f"battery {V} V: headlights come on when the sensor is above "+", ".join(f"{R*.65/(V-.65):.1f}K with {R}K" for R in (10,47,100)))
# 6 remote's eye looks to the front, 13.3 plates up, along y=2
ez=13.3*P; ex=8*S; steep=0
for p in real:
    if p["kind"]=="panel" or p["x"]>=8: continue
    if p["y"]<=2<p["y"]+p["dy"] and (p["z"]+p["dz"])*P>ez: steep=max(steep,math.degrees(math.atan2((p["z"]+p["dz"])*P-ez,ex-(p["x"]+p["dx"])*S)))
print(f"remote's eye: clear view to the front from {steep:.0f} degrees up");
if steep>26: fail(      # the sensor wall costs some view; the booklet says so
    "remote's eye blocked")
# 6b the police light must not shine on the sensor: every straight line from the light to the sensor meets a solid block
lamp=next(p for p in PARTS if p["kind"]=="rainbow"); leak=0
for ly in range(1,32,3):
    for lz in (lamp["z"]*P+.2,(lamp["z"]+3)*P-.2):
        for sy in (13.5,16,18.5):
            A=(lamp["x"]*S,ly,lz); Z=(2.5*S,sy,15*P+1.6); hit=False
            for i in range(1,400):
                t=i/400; q=[A[k]+(Z[k]-A[k])*t for k in range(3)]
                if any(b["kind"]!="panel" and b["x"]*S<=q[0]<=(b["x"]+b["dx"])*S and b["y"]*S<=q[1]<=(b["y"]+b["dy"])*S and b["z"]*P<=q[2]<=(b["z"]+b["dz"])*P for b in real if b is not lamp and b["kind"]!="ldr"): hit=True; break
            leak+=not hit
print("lines from the police light that reach the sensor:",leak)
if leak: fail("police light shines on the sensor")
# 6c a finger must reach the engine switch: nothing above it, and nothing above the studs behind it
for b in real:
    if b["z"]>=12 and cells(b)&{(9,1),(9,2),(10,1),(10,2)}: fail(f"engine switch is covered by {b['inv']}")
# 7 belt: rod, bushing and band on the same side as each other
mo=next(p for p in PARTS if p["kind"]=="motor"); bu=next(p for p in PARTS if p["kind"]=="bush"); bd=next(p for p in PARTS if p["kind"]=="band"); side="LEFT" if mo.get("flip") else "RIGHT"
print("motor rod, bushing and band are on the",side)
if (bu["y"]<0)!=(side=="LEFT") or (bd["y"]<0)!=(side=="LEFT"): fail("bushing or band is not on the motor rod's side")
def hull(cs,n=1440): return sum(max(x*math.cos(a)+z*math.sin(a)+r for x,z,r in cs)*2*math.pi/n for a in (2*math.pi*i/n for i in range(n)))
g_,b_,ax=11.0,2.9,5.8; fl=hull([(16,ax,g_),(56,ax,g_),(8,6*P+3*P+9.6,b_)])
for dz in(-2,0,2):
    c=hull([(8,ax,g_),(56,ax,g_),(72,3*P+9.6+dz,b_)]); print(f"belt path {c:.0f} mm, Parade Float {fl:.0f} mm ({100*c/fl:.0f}%)")
    if not .95<c/fl<1.06: fail("belt path")
print("ground clearance mm:",round(12-5.8,1)); print("size mm:",16*S,"long,",21*P+6.2,"tall")
print("RESULT","ALL CHECKS PASS" if ok else "PROBLEMS"); sys.exit(not ok)
