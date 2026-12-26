import itertools, collections, sys
from traffic import PARTS, TOTAL
from car import PARTS as CAR
bad=[]
cells=lambda p:{(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
for a,b in itertools.combinations(PARTS,2):
    if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: bad.append(f"overlap {a['inv']}/{b['inv']}")
for i,p in enumerate(PARTS):
    n=sum(len(cells(p)&cells(q)) for q in PARTS[:i] if q["z"]+q["dz"]==p["z"] and q["kind"]!="tile")
    print(p["step"],p["inv"],f"on {n}/{p['dx']*p['dy']} studs")
    if i and not n: bad.append("no support "+p["inv"])
adj=collections.defaultdict(set)
for (i,a),(j,b) in itertools.permutations(enumerate(PARTS),2):
    if a["z"]+a["dz"]==b["z"] and cells(a)&cells(b): adj[i].add(j); adj[j].add(i)
seen={0}; q=[0]
while q:
    for n in adj[q.pop()]-seen: seen.add(n); q.append(n)
if len(seen)!=len(PARTS): bad.append("not one piece")
cnt=collections.Counter(p["inv"] for p in PARTS); car=collections.Counter(p["inv"] for p in CAR if not p.get("bench"))
print("parts",sum(cnt.values()))
for k,n in cnt.items():
    left=TOTAL[k]-car[k]
    if n>left: bad.append(f"{k}: need {n}, only {left} left beside the car")
clear=set(p["inv"] for p in CAR)&set(cnt); print("shared with car, enough for both:",{k:(cnt[k],car[k],TOTAL[k]) for k in clear})
def solve(press,upto=99):
    par={}
    def f(a):
        par.setdefault(a,a)
        while par[a]!=a: a=par[a]
        return a
    def u(a,b): par[f(a)]=f(b)
    gold=collections.defaultdict(list); L=[]
    for n,p in enumerate(p for p in PARTS if p["step"]<=upto):
        k=p["kind"]; x,y,z=p["x"],p["y"],p["z"]; e=(x+p["dx"]-1,y+p["dy"]-1)
        def g(c):
            for zz in (z,z+p["dz"]): gold[c,zz].append((n,c))
            return (n,c)
        if k=="usb":
            for c in ((x,y),(e[0],y)): u(g(c),"-")
            for c in ((x,e[1]),e): u(g(c),"+")
        elif k=="wire": u(g((x,y)),g(e))
        elif k=="button":
            a,b=g((x,y)),g(e)
            if p["who"] in press: u(a,b)
        elif k=="led4": L.append((p["who"],g(p["plus"]),g(p["minus"])))
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    if f("+")==f("-"): bad.append(f"SHORT step {upto} press {press}")
    return {w for w,a,b in L if (f(a),f(b))==(f("+"),f("-"))}
for pr in ("","g","r","gr"):
    r=solve(pr); print("pressed",pr or "-","-> on",sorted(r))
    if r!=set(pr): bad.append("wrong lights for "+pr)
    for s in range(1,11): solve(pr,s)
if solve("g",6)!={"g"}: bad.append("green test at step 6 fails")
for b in (p for p in PARTS if p["kind"]=="button"):
    top=b["z"]+3; mid={(b["x"]+i,b["y"]+j) for i in range(b["dx"]) for j in range(b["dy"])}-{(b["x"],b["y"]),(b["x"]+b["dx"]-1,b["y"]+b["dy"]-1)}
    if [p for p in PARTS if p["z"]>=top and cells(p)&mid]: bad.append("something above button "+b["who"])
if min(p["x"] for p in PARTS)!=0: bad.append("plug side blocked")
print("RESULT",bad or "ALL CHECKS PASS"); sys.exit(bool(bad))
