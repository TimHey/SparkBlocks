"""Checks the helicopter: overlaps, support, one piece, stock, wiring in every state and after every step, likely mistakes,
rotor and tail wheel clearance, finger room at the switches, room for the charger, and balance on the skids."""
import itertools, math, collections, copy, sys
from heli import PARTS, STOCK, LAST, SHAFT, Z_MOTOR
from car import S, P
ok=True
def fail(m):
    global ok; ok=False; print("FAIL",m)
body=[p for p in PARTS if p["dx"] and p["dy"] and p["dz"]]
def cells(p): return {(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
def name(p): return f"{p['inv']} {p['x'],p['y'],p['z']}"
assert [p["step"] for p in PARTS]==sorted(p["step"] for p in PARTS),"parts must be listed in step order"
# 1 fit
for a,b in itertools.combinations(body,2):
    if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: fail(f"overlap {name(a)} / {name(b)}")
# 2 support: studs held below or above when the part goes on. Steps 4 and 5 are built apart and joined in step 6.
def held(p,on): return sum(len(cells(p)&cells(q)) for q in on if q["z"]+q["dz"]==p["z"] or q["z"]==p["z"]+p["dz"])
for i,p in enumerate(body):
    st=p["step"]; on=[q for q in body[:i] if (q["step"] in (4,5))==(st in (4,5)) or st>6]
    n=held(p,on); full=len(cells(p)); total=held(p,[q for q in body if q is not p])
    print(f"  step {st:2d} {name(p):42s} studs held when placed {n:2d}, when finished {total:2d}")
    if st not in (1,4) and n<1: fail(f"nothing holds {name(p)}")
    if total<2: fail(f"weak {name(p)}")
nose=[p for p in body if p["step"] in (4,5)]; rest=[p for p in body if p["step"]<=3]
joint=sum(len(cells(a)&cells(b)) for a in nose for b in rest if a["z"]==b["z"]+b["dz"]); print("nose joins the battery with",joint,"studs")
if joint<4: fail("weak nose joint")
def one_piece(ps):
    seen={0}; q=[0]
    while q:
        a=ps[q.pop()]
        for j,b in enumerate(ps):
            if j not in seen and cells(a)&cells(b) and (a["z"]+a["dz"]==b["z"] or b["z"]+b["dz"]==a["z"]): seen.add(j); q.append(j)
    return len(seen)==len(ps)
for n in [2,3]+list(range(6,LAST+1)):
    if not one_piece([p for p in body if p["step"]<=n]): fail(f"not one piece after step {n}")
if not one_piece(nose): fail("nose is not one piece")
# 3 stock
cnt=collections.Counter(p["inv"] for p in PARTS)
for k,n in cnt.items():
    if n>STOCK[k]: fail(f"need {n} {k}, have {STOCK[k]}")
print("parts used:",sum(cnt.values()),dict(cnt))
# 4 wiring. A gold stud conducts top to bottom. Joints happen only where two gold studs meet.
def solve(parts,light,engine,joined=True):
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    gold=collections.defaultdict(list); L={}; stw=[]; cab=0; n20=None
    for n,p in enumerate(parts):
        k=p["kind"]; x,y,z=p["x"],p["y"],p["z"]
        if k=="cable": cab+=1
        if not(p["dx"] and p["dy"] and p["dz"]): continue
        X,Y,Z=x+p["dx"]-1,y+p["dy"]-1,z+p["dz"]; side=p["step"] in (4,5) and not joined
        def g(cx,cy):
            t=(n,cx,cy); f(t); gold[cx,cy,z,side].append(t); gold[cx,cy,Z,side].append(t); return t
        if k=="batteryb":
            if p.get("turned"): u(g(X,Y),"B+"); u(g(X,y),"B-")
            else: u(g(x,y),"B+"); u(g(x,Y),"B-")
        elif k=="wire": u(g(x,y),g(X,Y))
        elif k=="switch":
            a,b=g(x,y),g(X,Y)
            if light if p["sid"]=="lights" else engine: u(a,b)
        elif k in ("ledy","rainbow"): L[k]=(g(*p["plus"]),g(*p["minus"]))
        elif k=="r300":
            cx=X if p.get("turned") else x; L["main rotor"]=(g(cx,y),g(cx,Y))
        elif k=="motor": n20=(g(x,Y),g(X,Y)); L["tail rotor"]=n20
        elif k=="stw": stw.append(g(*p["gold"]))
    if n20 and cab>=1: u(stw[0],n20[0])
    if n20 and cab>=2: u(stw[1],n20[1])
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    v=lambda t:"+" if f(t)==f("B+") else "-" if f(t)==f("B-") else "."
    return dict(short=f("B+")==f("B-"),load={n:v(a)+v(b) for n,(a,b) in L.items()})
states=list(itertools.product((0,1),repeat=2))
for l,e in states:
    s=solve(PARTS,l,e); L=s["load"]; print(f"light switch {l} engine switch {e}: {L}")
    if s["short"]: fail("short")
    if any((L[k]=="+-")!=bool(l) for k in ("ledy","rainbow")): fail("lights wrong")
    if any((L[k]=="+-")!=bool(e) for k in ("main rotor","tail rotor")): fail("motors wrong")
for n in range(3,LAST+1):
    for i in range(1,1+sum(p["step"]==n for p in PARTS) or 2):         # also after every single block inside the step
        sub=[p for p in PARTS if p["step"]<n]+[p for p in PARTS if p["step"]==n][:i]
        for st in states:
            s=solve(sub,*st,joined=n>=6)
            if s["short"]: fail(f"short in step {n}")
            if "-+" in s["load"].values(): fail(f"backwards in step {n}")
for n,want in ((10,("ledy","rainbow")),(14,("main rotor",)),(19,("tail rotor","main rotor"))):
    s=solve([p for p in PARTS if p["step"]<=n],1,1)["load"]
    if any(s[k]!="+-" for k in want): fail(f"test at step {n} would not work: {s}")
print("no short circuit after any block in any switch position" if ok else "see FAIL")
def variant(what,test,allowed_short=False,**ch):
    ps=copy.deepcopy(PARTS); hit=0
    for p in ps:
        if test(p): hit+=1; p.update({k:v(p) if callable(v) else v for k,v in ch.items()})
    assert hit,what
    r=[solve(ps,*s) for s in states]; short=any(x["short"] for x in r); on=r[-1]["load"]
    print(f"  mistake: {what:38s} short: {'YES' if short else 'no'}   with both switches on: {on}")
    if short: fail("a likely mistake shorts the battery")
variant("battery turned around",lambda p:p["kind"]=="batteryb",turned=True)
variant("white light turned around",lambda p:p["kind"]=="ledy",plus=(0,3),minus=(0,0))
variant("rainbow light turned around",lambda p:p["kind"]=="rainbow",plus=(0,3),minus=(0,0))
variant("big motor turned around",lambda p:p["kind"]=="r300",turned=True)
variant("one green block turned around",lambda p:p["kind"]=="stw" and p["y"]==0,gold=(10,0))
print("  jumper wires swapped: only changes which way the tail rotor spins")
# 5 moving parts. Fan size read from the official drawing: about 49 mm across.
R=24.5; low=Z_MOTOR+8.5+16-1.5; near=0
for p in PARTS:
    if p["kind"] in ("fan","coupler","pin"): continue
    if p["kind"]=="cable": tops=[(p["a"],p["b"],max(p["a"][2],p["b"][2])+p["up"])]; near=max(near,tops[0][2]); continue
    top=(p["z"]+p["dz"])*P+1.7
    if p["kind"]=="r300": top=Z_MOTOR+7.5
    dx=max(p["x"]*S-SHAFT[0],0,SHAFT[0]-(p["x"]+max(p["dx"],1))*S); dy=max(p["y"]*S-SHAFT[1],0,SHAFT[1]-(p["y"]+max(p["dy"],1))*S)
    if math.hypot(dx,dy)<R+3: near=max(near,top)
print(f"lowest blade edge {low:.0f} mm up, highest thing under it {near:.0f} mm, gap {low-near:.0f} mm")
if low-near<8: fail("blades too close")
w=next(p for p in PARTS if p["kind"]=="wheel"); wz=w["zc"]
for b in body:
    if b["y"]<0 and b["x"]*S<w["x"]*S+12.5 and (b["x"]+b["dx"])*S>w["x"]*S-12.5 and (b["z"]+b["dz"])*P>wz-12.5: fail(f"tail wheel hits {name(b)}")
gap=math.hypot(max(0,(w["x"]*S-12)-(SHAFT[0]+R)),0); print(f"tail wheel to blade tips: {gap:.0f} mm")
if gap<10: fail("tail wheel under the blades")
# 6 finger room at the knobs, and the charger hole
for p in body:
    if p["kind"]!="switch": continue
    k={(p["x"]+1,p["y"]),(p["x"]+2,p["y"])}; top=p["z"]+3
    for b in body:
        if cells(b)&k and b["z"]>=top: fail(f"{p['sid']} knob is covered by {name(b)}")
    d=math.hypot((p["x"]+2)*S-SHAFT[0],(p["y"]+.5)*S-SHAFT[1]); print(f"{p['sid']} knob: {d:.0f} mm from the shaft, {low-top*P-4:.0f} mm below the blades")
    if low-top*P-4<20: fail("knob too close to the blades")
for b in body:
    if b["x"]>=11 and b["z"]<3 and b["z"]+b["dz"]>0 and cells(b)&{(x,y) for x in range(11,20) for y in range(4)}: fail(f"charger hole blocked by {name(b)}")
# 7 balance. Weights in grams are guesses, so try the heavy parts lighter and heavier too.
G={"Battery block":45,"Big motor":32,"N20 motor":20}; per=.29      # plain bricks: about 0.29 g per stud per brick height
def cg(b,m,t):
    W=dict(zip(G,(b,m,t))); w=x=0
    for p in PARTS:
        g_=W.get(p["inv"],len(cells(p))*p["dz"]/3*per if p in body else 3); c=p["x"]+p["dx"]/2 if p in body else {"cable":13.5,"wheel":17}.get(p["kind"],SHAFT[0]/S); w+=g_; x+=g_*c
    return x/w,w
lo,hi=1,13
for b,m,t in itertools.product((30,45,60),(20,32,45),(12,20,30)):
    c,_=cg(b,m,t)
    if not lo+2<c<hi-2: fail(f"tips over: balance point {c:.1f}")
c,wt=cg(45,32,20); print(f"balance point x={c:.1f} studs, skids reach from {lo} to {hi}; about {wt:.0f} g")
print("size mm:",20*S,"long,",6*S,"wide,",round(Z_MOTOR+8.5+16+8+7*P),"tall")
print("RESULT","ALL CHECKS PASS" if ok else "PROBLEMS"); sys.exit(not ok)
