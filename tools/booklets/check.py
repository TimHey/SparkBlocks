"""Checks the car: overlaps, support, stock, wiring in every switch state, belt stretch vs the official Parade Float."""
import itertools, math, collections, sys
from car import PARTS, STOCK, S, P, part, BLK
FLIP='flip' in sys.argv
if FLIP:
    PARTS=[p for p in PARTS if not (p['inv']=='Red wire 1x2' and p['x']==8)]+[part('wire','Black wire 1x2',8,0,12,2,1,3,BLK,17)]
ok = True
def fail(m):
    global ok; ok = False; print("FAIL", m)
LIM=99
body = [p for p in PARTS if p["dx"] and p["dy"] and p["dz"]]
def cells(p): return {(p["x"]+i, p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
# 1 overlaps
for a, b in itertools.combinations(body, 2):
    if cells(a) & cells(b) and a["z"] < b["z"]+b["dz"] and b["z"] < a["z"]+a["dz"]:
        fail(f"overlap {a['inv']} / {b['inv']}")
# axles (radius 2.4mm) against bodies between the beams
for ax in (p for p in PARTS if p["kind"] == "axle"):
    for b in body:
        if b.get("bench") or b["kind"] == "beam": continue
        zc = ax["z"]*P
        if b["z"]*P < zc+2.4 and (b["z"]+b["dz"])*P > zc-2.4 and b["x"] < ax["x"]+.3 and b["x"]+b["dx"] > ax["x"]-.3:
            fail(f"axle hits {b['inv']}")
# 2 support at the moment each part is added (bench holds step 1-2)
print("contacts when placed (studs below / above):")
for i, p in enumerate(body):
    if p.get("bench"): continue
    lo = sum(len(cells(p) & cells(q)) for q in body[:i] if q["z"]+q["dz"] == p["z"] and q["kind"] not in ("tile",))
    if lo < 1: fail(f"no support {p['inv']} at {p['x'],p['y'],p['z']}")
    full = p["dx"]*p["dy"]
    print(f"  step {p['step']:2d} {p['inv']:28s} {lo}/{full}")
# whole car one piece without the bench
import collections
adj = collections.defaultdict(set); idx = [p for p in body if not p.get("bench")]
for i, a in enumerate(idx):
    for j, b in enumerate(idx):
        if a["z"]+a["dz"] == b["z"] and cells(a) & cells(b): adj[i].add(j); adj[j].add(i)
seen = {0}; q = [0]
while q:
    for n in adj[q.pop()] - seen: seen.add(n); q.append(n)
if len(seen) != len(idx): fail("car is not one connected piece")
# 3 stock
cnt = collections.Counter(p["inv"] for p in PARTS)
for k, n in cnt.items():
    if n > STOCK[k]: fail(f"need {n} {k}, have {STOCK[k]}")
print("parts used:", sum(cnt.values()), dict(cnt))
# 4 wiring: node = (x,y,z interface); a gold stud conducts top<->bottom
def solve(sw_lights, sw_engine, remote_on):
    par = {}
    def f(a):
        par.setdefault(a, a)
        while par[a] != a: a = par[a]
        return a
    def u(a, b): par[f(a)] = f(b)
    loads = []; rin = None; gold = collections.defaultdict(list)
    for n, p in enumerate(q for q in body if q["step"]<=LIM):
        k = p["kind"]; x, y, z = p["x"], p["y"], p["z"]; X, Y, Z = x+p["dx"]-1, y+p["dy"]-1, z+p["dz"]
        def term(c): return (n, c)
        def g(c):
            gold[(c, z)].append(term(c)); gold[(c, Z)].append(term(c)); return term(c)
        if k == "battery":
            u(g((7,0)), "B-")
            u(g((7,3)), "B+")     # gold studs only at the end away from the charging port
        elif k == "wire": u(g((x,y)), g((X,Y)))
        elif k == "switch":
            a, b = g((x,y)), g((X,Y))
            if (sw_lights if p["sid"] == "lights" else sw_engine): u(a, b)
        elif k == "cross":
            u(g((x,y)), g((X,Y))); u(g((x,Y)), g((X,y)))
        elif k == "led": loads.append(("light@"+str(p["plus"]), g(p["plus"]), g(p["minus"])))
        elif k == "motor": loads.append(("motor", g((8,3)), g((9,3))) if FLIP else ("motor", g((9,0)), g((8,0))))     # listed as (plus, minus) for FORWARD
        elif k == "remote":                                               # input row = front row (x), output row = x+1, as Fig 14
            ip, im, op, om = g((x,Y)), g((x,y)), g((X,Y)), g((X,y))
            u(im, om); rin = (ip, im)
            if remote_on: u(ip, op)
    for lst in gold.values():
        for a, b in zip(lst, lst[1:]): u(a, b)
    v = lambda t: "+" if f(t) == f("B+") else "-" if f(t) == f("B-") else "."
    if f("B+") == f("B-"): fail(f"SHORT CIRCUIT lights={sw_lights} engine={sw_engine} remote={remote_on}")
    return {**{n: v(a)+v(b) for n, a, b in loads}, "remote_in": v(rin[0])+v(rin[1]) if rin else ""}
for L, E, R in itertools.product((0,1), repeat=3):
    r = solve(L, E, R)
    lights = all(r[k] == "+-" for k in r if k.startswith("light"))
    none = not any(r[k] in ("+-", "-+") for k in r if k.startswith("light"))
    motor = r["motor"] == "+-"
    print(f"lights sw {L} engine sw {E} remote {R}: {r}")
    if (L and not lights) or (not L and not none): fail("lights wrong")
    if motor != bool(E and R): fail("motor wrong")
    if r["motor"] == "-+": fail("motor backwards")
    if r["remote_in"] != "+-": fail("remote block fed wrongly")
for LIM in range(3,21):
    for st in itertools.product((0,1),repeat=3):
        r=solve(*st)
        for n,s_ in r.items():
            if s_=="-+": fail(f"step {LIM}: {n} backwards")
print("no short circuit after any step, any switch position" if ok else "see FAIL")
LIM=99
# receiver eye: straight view forward along its column
eye=next(p for p in PARTS if p["kind"]=="remote"); ec=(eye["y"]+2)
for p in body:
    if p["x"]+p["dx"]<=8 and p["y"]<=ec<p["y"]+p["dy"] and p["z"]+p["dz"]>12: print("in front of eye:",p["inv"]); 
# 5 belt: hull length around pulleys (mm)
def hull(cs, n=1440):
    # support-function perimeter: integral of h(theta)
    t = 0
    for i in range(n):
        a = 2*math.pi*i/n
        t += max(x*math.cos(a)+z*math.sin(a)+r for x, z, r in cs)*2*math.pi/n
    return t
g, b, ax = 11.0, 2.9, 5.8
floatL = hull([(16,ax,g),(56,ax,g),(8,6*P+3*P+9.6,b)])          # Parade Float: motor on wires on battery
for dz in (-2, 0, 2):
    car = hull([(8,ax,g),(56,ax,g),(72,3*P+9.6+dz,b)])
    print(f"belt path: float {floatL:.0f} mm, car {car:.0f} mm ({100*car/floatL:.0f}%), shaft offset {dz:+d} mm; stretch vs 33 mm ring {car/(33*math.pi):.2f}x")
print("bushing-to-rear-wheel gap mm:", round(math.hypot(16, 19.2-5.8)-12-3.7, 1))
print("ground clearance under beams mm:", round(12-5.8, 1))
print("RESULT", "ALL CHECKS PASS" if ok else "PROBLEMS"); sys.exit(not ok)
