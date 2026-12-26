"""Renders every picture the tank booklet needs, in parallel. Almost all views are from behind, so picture left = tank left."""
import os,sys,json,copy,time
from concurrent.futures import ProcessPoolExecutor
from tank import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"kshots"); NB="#41454F"
B=(24,50); LOW=(38,30); LEFT=(-40,34)
VIEW={1:(24,42),2:(24,42),3:(24,42),4:(24,46),5:(58,24),6:(58,24),7:(58,20),13:LEFT,16:(40,40),17:(34,36),18:(140,40),19:(24,46),20:(24,42),21:(24,42),22:(-30,-46),23:(34,40),24:(30,42)}
mm=lambda q:(q[0]*S,q[1]*S,q[2]*P)
PTS={1:{"front":(4.5,.5,4.3),"back":(12.5,7.5,4.3)},2:{"front":(4,.5,4.3),"back":(13,4,5.5)},3:{"out":(2.5,6.5,9.4)},
 4:{"gold":(2,4,6.5),"rodr":(2,9.2,3),"rodl":(2,-1,3.4),"hole":(3,5.96,4.8)},5:{"a":(6,8.7,2.8),"b":(10,8.7,2.8)},6:{"m":(2,9,3)},7:{"t":(8,8.6,6.6)},
 8:{"a":(1.5,4,9.3),"b":(3,5.5,9.3),"g":(1.5,2.5,9.3)},9:{"r":(3.5,2.5,9.3)},10:{"plus":(5.5,2.5,9.4),"minus":(5.5,5.5,9.4),"usb":(13,4,7.5)},
 11:{"b":(1.5,5,12.3),"r1":(2.5,2.6,12.3),"r2":(2.5,5,12.3)},12:{"eye":(4.6,3.5,14),"plus":(6,2.6,10.5),"wall":(3.5,5,12.3)},
 13:{"track":(8,-.6,6.6),"eye":(4.6,3.5,14)},14:{"r":(4,1.5,12.3),"g":(4,6.5,12.3)},15:{"sw":(2.5,3,15.8),"r":(5.5,1.6,15.4)},
 16:{"sw":(2.5,3,15.8),"track":(8,8.6,6.6)},17:{"gun":(.6,4,19.8),"bush":(4.3,4,20.6),"hole":(4,4,19.8),"wall":(3.5,5.6,17)},18:{"f":(6,8,10.3),"s":(.4,3.5,13.6),"s1":(.4,6.5,10.6),"b":(11.4,4.5,12.3),"d":(10,5,12.4)},
 19:{"g":(5,3.5,12.3),"r":(4.5,5,12.3),"c1":(5.5,2.5,12.3),"c2":(5.5,5.5,12.3)},
 20:{"b":(1.5,2,7.9),"b2":(1.5,6,7.9),"g":(.5,6.5,7.3)},21:{"g":(.5,3.4,13.3),"w":(1.6,4.4,10.3),"l":(1.5,.5,10.4)},
 24:{}}
C=lambda x,y,z:(x+CTL[0],y+CTL[1],z+CTL[2])
def dark(ps):
    ps=copy.deepcopy(ps)
    for p in ps:
        if p["color"]==BLK and p["kind"] not in("axle","axlex"): p["color"]=NB
    return ps
def job(a):
    from render import render,Cam
    n,ps,v,new,fr,w,pts,flip=a
    im,pj=render(dark(ps),Cam(*v),w,new,frame=fr); q={k:pj(p) for k,p in pts.items()}
    if flip: im=im.rotate(180); q={k:(im.width-x,im.height-y) for k,(x,y) in q.items()}
    im.save(os.path.join(OUT,n+".png")); return n,{"size":im.size,"pts":q}
def jobs():
    J=[]
    for n in range(1,22):
        c=n in(20,21); ps=at(n,c); new=[i for i,p in enumerate(ps) if p["step"]==n]
        fr=at(21,True) if c else at(3) if n<3 else at(7) if n<8 else at(15) if n<17 else at(18)
        J.append((f"s{n:02d}",ps,VIEW.get(n,B),new,fr,1300,{k:mm(q) for k,q in PTS[n].items()},False))
    T=at(24,False); two=T+cables(("-f","l"))
    p22={"l":(SOCK["right"][0]+5,SOCK["right"][1],SOCK["right"][2]-1.4),"m":(SOCK["minus"][0]+5,SOCK["minus"][1],SOCK["minus"][2]-1.4),"p":(PORT["-"][0]+6,PORT["-"][1],PORT["-"][2]),"free":(118,47,5),"freeb":(118,41,6)}
    J.append(("s22",two,VIEW[22],[len(two)-2,len(two)-1],T+cables(("-f","l"))[:1],1300,p22,True))
    J.append(("holes",at(24,False),(-30,-34),[],[part("tile","x",2.9,4.7,2.6,.2,2.4,4.2,RED,0)],700,{},True))
    full=moved(at(24))+cables(); CP=lambda k:(CSTW[k][0]+CTL[0]*S+2,CSTW[k][1]+CTL[1]*S,CSTW[k][2]+CTL[2]*P)
    p23={"p":(PORT["+"][0]+4,PORT["+"][1],PORT["+"][2]),"n":(PORT["-"][0]+6,PORT["-"][1],PORT["-"][2]),"t":(LSTW[0]-4,LSTW[1],LSTW[2]+5),"l":CP("l"),"r":CP("r"),"c":CP("c"),"bl":mm(C(1.5,2,8)),"br":mm(C(1.5,6,8)),"tr":mm((9,8.6,6.6)),"tl":mm((11,-.6,6.6))}
    J.append(("s23",full,VIEW[23],[len(full)-2,len(full)-1],None,1500,p23,False)); J.append(("s24",full,VIEW[24],[],None,1500,p23,False))
    T=at(18); L=at(23,False)
    J+=[("cover",T,(146,24),[],None,2000,{},False),("sides",T,(28,42),[],None,1300,{"front":mm((-1,4,19.8)),"left":mm((7,-1,9.6)),"right":mm((7,9,9.6)),"back":mm((13,4,7.5)),"port":mm((13,4,7.5)),"eye":mm((4.6,3.5,14))},False),
        ("drive",T,(33,30),[],None,1500,{"sw":mm((2.5,3,15.8))},False),("gunfix",[*(p for p in at(18) if p["kind"] not in("axlex","bushx")),part("axlex","x",2.4,4,18,6,0,0,BLK,17),*(part("bushx","x",x,4,18,0,0,0,YEL,17) for x in(2.48,4.02,7.9))],(60,20),[],None,1000,{},False)]
    seen=set()
    for p in PARTS:
        if p["inv"] in seen: continue
        seen.add(p["inv"]); q=copy.deepcopy(p); q.pop("rot",None); k=q["kind"]; v=(43,32) if k in("motor","stw") else (128,32)
        if k=="motor": q=copy.deepcopy(next(x for x in PARTS if x.get("mid")=="R")); v=(38,32)
        if k=="band": q["icon"]=True; q.pop("cs")
        if k=="remote": v=(222,34)
        J.append(("i_"+p["inv"].replace(" ","_").replace(",",""),[q],v,[],None,420,{},False))
    J.append(("i_Jumper_wire",[part("cable","Jumper wire",0,0,0,0,0,0,"#D5262B",0,a=(0,0,0),b=(70,0,0),up=26)],(80,20),[],None,420,{},False))
    return J
if __name__=="__main__":
    os.makedirs(OUT,exist_ok=True); t=time.time(); only=sys.argv[1:]; J=[j for j in jobs() if not only or j[0] in only]
    f=os.path.join(OUT,"meta.json"); meta=json.load(open(f)) if only and os.path.exists(f) else {}
    J.sort(key=lambda j:-j[5]*len(j[1]))
    with ProcessPoolExecutor(max(2,min(10,(os.cpu_count() or 4)-4))) as ex:
        for n,m in ex.map(job,J): meta[n]=m
    json.dump(meta,open(f,"w")); print(len(J),"pictures in",round(time.time()-t),"s")
