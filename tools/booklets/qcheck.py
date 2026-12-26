import itertools, collections, sys
from quiz import PARTS, STOCK
bad=[]
cells=lambda p:{(p["x"]+i,p["y"]+j) for i in range(p["dx"]) for j in range(p["dy"])}
for a,b in itertools.combinations(PARTS,2):
    if cells(a)&cells(b) and a["z"]<b["z"]+b["dz"] and b["z"]<a["z"]+a["dz"]: bad.append(f"overlap {a['inv']}/{b['inv']}")
for i,p in enumerate(PARTS):
    n=sum(len(cells(p)&cells(q)) for q in PARTS[:i] if q["z"]+q["dz"]==p["z"])
    print(p["step"],p["inv"],f"rests on {n} of {p['dx']*p['dy']} studs")
    if p["z"] and not n: bad.append("no support "+p["inv"])
adj=collections.defaultdict(set)
for (i,a),(j,b) in itertools.permutations(enumerate(PARTS),2):
    if a["z"]+a["dz"]==b["z"] and cells(a)&cells(b): adj[i].add(j); adj[j].add(i)
seen={0}; q=[0]
while q:
    for n in adj[q.pop()]-seen: seen.add(n); q.append(n)
if len(seen)!=len(PARTS): bad.append("not one piece")
cnt=collections.Counter(p["inv"] for p in PARTS)
bad+=[f"too many {k}" for k,n in cnt.items() if n>STOCK[k]]
print("parts",sum(cnt.values()),dict(cnt))
def solve(press,upto=99,turn=()):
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
        if k=="battery":
            u(g((e[0],y)),"-")
            u(g(e),"+")
        elif k=="wire": u(g((x,y)),g(e))
        elif k=="button":
            a,b=g((x,y)),g(e)
            if p["who"] in press: u(a,b)
        elif k=="led4":
            a,b=g(p["plus"]),g(p["minus"]); a,b=(b,a) if p["who"] in turn else (a,b); L.append((p["who"],a,b,p.get("both")))
    for l in gold.values():
        for a,b in zip(l,l[1:]): u(a,b)
    if f("+")==f("-"): bad.append(f"SHORT step {upto} press {press}")
    return {w for w,a,b,both in L if (f(a),f(b))==(f("+"),f("-")) or both and (f(b),f(a))==(f("+"),f("-"))}
for pr in ((),(1,),(2,),(1,2)):
    r=solve(pr); print("pressed",pr,"-> lights on",r)
    if r!=set(pr): bad.append(f"wrong lights for {pr}")
    if solve(pr,turn=(2,))!=set(pr): bad.append("two-color light fails when turned")
    for s in range(2,9): solve(pr,s)
print("green light in backwards lights up?",1 in solve((1,2),turn=(1,)))
usb=[p["inv"] for p in PARTS if p["x"]<4 and p["z"]==3 and cells(p)&{(3,1),(3,2)}]; print("blocking charging hole:",usb); bad+=usb
print("RESULT",bad or "ALL CHECKS PASS"); sys.exit(bool(bad))
