"""Small z-buffer renderer: flat-shaded bricks with black outlines, blue glow round new parts."""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from car import S, P
GOLD="#D9A62E"; SEG=20
from fonts import BOLD as F
def rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)], float)
def mix(a,b,t): return rgb(a)*(1-t)+rgb(b)*t
_tex = {}
def tex(text, fg="#FFFFFF", size=80):
    k=(text,fg)
    if k not in _tex:
        f=ImageFont.truetype(F,size); b=f.getbbox(text)
        im=Image.new("L",(b[2]-b[0]+8,b[3]-b[1]+8),0); ImageDraw.Draw(im).text((4-b[0],4-b[1]),text,font=f,fill=255)
        _tex[k]=(np.array(im),rgb(fg))
    return _tex[k]

class Scene:
    def __init__(s): s.tris=[]; s.fid=0; s.cur=0
    def face(s, pts, color, n=None, texture=None, uv=None, newid=True, bias=0.0):
        if newid: s.fid+=1
        pts=[np.array(p,float) for p in pts]
        if n is None: n=np.cross(pts[1]-pts[0],pts[2]-pts[0])
        n=np.array(n,float); n/=np.linalg.norm(n)+1e-12
        c=color if isinstance(color,np.ndarray) else rgb(color)
        for i in range(1,len(pts)-1):
            s.tris.append((pts[0],pts[i],pts[i+1],c,n,s.fid,s.cur,texture,None if uv is None else (uv[0],uv[i],uv[i+1]),bias))
    def box(s,x0,y0,z0,x1,y1,z1,c):
        f=s.face
        f([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],c,(0,0,1)); f([(x0,y0,z0),(x0,y1,z0),(x1,y1,z0),(x1,y0,z0)],c,(0,0,-1))
        f([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],c,(0,-1,0)); f([(x0,y1,z0),(x0,y1,z1),(x1,y1,z1),(x1,y1,z0)],c,(0,1,0))
        f([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],c,(-1,0,0)); f([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],c,(1,0,0))
    def cyl(s,c0,axis,L,r,color,caps=True,capcolor=None,seg=SEG):
        """cylinder from c0 along axis ('x','y','z') for length L"""
        a={'x':0,'y':1,'z':2}[axis]; u,v=[(1,2),(2,0),(0,1)][a]
        ring=[]
        for i in range(seg):
            t=2*math.pi*i/seg; p=np.array(c0,float); p[u]+=r*math.cos(t); p[v]+=r*math.sin(t); n=np.zeros(3); n[u]=math.cos(t); n[v]=math.sin(t); ring.append((p,n))
        d=np.zeros(3); d[a]=L
        s.fid+=1
        for i in range(seg):
            (p,n),(q,m)=ring[i],ring[(i+1)%seg]; s.face([p,q,q+d,p+d],color,n+m,newid=False)
        if caps:
            nn=np.zeros(3); nn[a]=1; cc=capcolor or color
            s.face([p+d for p,_ in ring],cc,nn); s.face([p for p,_ in ring][::-1],cc,-nn)
    def disc(s,c,axis,sign,r,color,bias=.12,seg=SEG):
        a={'x':0,'y':1,'z':2}[axis]; u,v=[(1,2),(2,0),(0,1)][a]; pts=[]
        for i in range(seg):
            t=2*math.pi*i/seg; p=np.array(c,float); p[u]+=r*math.cos(t); p[v]+=r*math.sin(t); p[a]+=sign*bias; pts.append(p)
        n=np.zeros(3); n[a]=sign; s.face(pts,color,n)
    def text(s,t,center,right,up,h,fg="#FFFFFF",maxw=None):
        im,c=tex(t,fg); w=h*im.shape[1]/im.shape[0]
        if maxw and w>maxw: h*=maxw/w; w=maxw
        R=np.array(right,float); U=np.array(up,float); C=np.array(center,float); N=np.cross(R,U); C=C+N*.15
        s.face([C-R*w/2-U*h/2,C+R*w/2-U*h/2,C+R*w/2+U*h/2,C-R*w/2+U*h/2],c,N,texture=im,uv=[(0,1),(1,1),(1,0),(0,0)],newid=False)

def studs(s,p,z,color,gold=(),skip=(),hollow=False):
    for i in range(p["dx"]):
        for j in range(p["dy"]):
            c=(p["x"]+i,p["y"]+j)
            if c in skip: continue
            s.cyl(((c[0]+.5)*S,(c[1]+.5)*S,z),'z',1.7,2.45,GOLD if c in gold else color,seg=16)

RX=(1,0,0); RXn=(-1,0,0); RY=(0,1,0); RYn=(0,-1,0); UP=(0,0,1)
def side_text(s,p,t,h=4.2,fg="#FFFFFF",faces="LRFB",dz=0):
    x0,y0,x1,y1=p["x"]*S,p["y"]*S,(p["x"]+p["dx"])*S,(p["y"]+p["dy"])*S; zc=(p["z"]+p["dz"]/2)*P+dz; xc,yc=(x0+x1)/2,(y0+y1)/2
    if "R" in faces: s.text(t,(xc,y1,zc),RXn,UP,h,fg,(x1-x0)*.86)
    if "L" in faces: s.text(t,(xc,y0,zc),RX,UP,h,fg,(x1-x0)*.86)
    if "F" in faces: s.text(t,(x0,yc,zc),RYn,UP,h,fg,(y1-y0)*.86)
    if "B" in faces: s.text(t,(x1,yc,zc),RY,UP,h,fg,(y1-y0)*.86)

def band_path(cs=None):
    cs=cs or [(8,5.8,11.0),(56,5.8,11.0),(72,19.2,2.9)]; pts=[]; prev=None
    for i in range(240):
        a=2*math.pi*i/240; k=max(cs,key=lambda c:c[0]*math.cos(a)+c[1]*math.sin(a)+c[2])
        pts.append((k[0]+k[2]*math.cos(a),k[1]+k[2]*math.sin(a),math.cos(a),math.sin(a)))
    return pts

def add(s,p):
    if p.get("rot"):                                   # draw it, then turn it half way round its middle
        t=Scene(); t.fid=s.fid; t.cur=s.cur; add(t,{**p,"rot":False}); C=np.array([(2*p["x"]+p["dx"])*S,(2*p["y"]+p["dy"])*S,0.]); F=np.array([-1.,-1,1])
        s.tris+=[(C+F*a,C+F*b,C+F*c_,col,n*F,f,cu,tx,uv,bi) for a,b,c_,col,n,f,cu,tx,uv,bi in t.tris]; s.fid=t.fid; return
    k=p["kind"]; c=p["color"]; x,y,z,dx,dy,dz=(p[q] for q in ("x","y","z","dx","dy","dz"))
    X0,Y0,Z0,X1,Y1,Z1=x*S,y*S,z*P,(x+dx)*S,(y+dy)*S,(z+dz)*P
    e=(x+dx-1,y+dy-1)
    if k in ("brick","brickh","beam","plate","tile"):
        s.box(X0,Y0,Z0,X1,Y1,Z1,c)
        if k!="tile": studs(s,p,Z1,c)
        if k in ("brickh","beam"):
            dark=mix(c,"#000000",.45); zc=Z0+5.8
            if dx>dy:
                for i in range(1,dx):
                    for yy,sg in ((Y0,-1),(Y1,1)): s.disc(((x+i)*S,yy,zc),'y',sg,3.0,mix(c,"#000000",.15)); s.disc(((x+i)*S,yy,zc),'y',sg,2.4,dark,.24)
            else:
                for j in range(1,dy):
                    for xx,sg in ((X0,-1),(X1,1)): s.disc((xx,(y+j)*S,zc),'x',sg,3.0,mix(c,"#000000",.15)); s.disc((xx,(y+j)*S,zc),'x',sg,2.4,dark,.24)
    elif k=="battery":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x+7,y),(x+7,y+3)})
        side_text(s,p,"BATTERY",4,"#222222","LR"); zc=(Z0+Z1)/2
        for xx in (X0+4,X0+60):
            s.text("+",(xx,Y1,zc),RXn,UP,3.6,"#222222"); s.text("\u2013",(xx,Y0,zc),RX,UP,1.1,"#222222")
        s.text("+",(X1,Y1-4,zc),RY,UP,3.6,"#222222"); s.text("\u2013",(X1,Y0+4,zc),RY,UP,1.1,"#222222")
        s.face([(X0-.12,Y0+11,zc-1.6),(X0-.12,Y0+11,zc+1.6),(X0-.12,Y0+21,zc+1.6),(X0-.12,Y0+21,zc-1.6)],"#33342F",(-1,0,0))
    elif k=="motor":
        fl=p.get("flip"); ty=y+3 if fl else y
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,ty),(x+1,ty)}); zc=(Z0+Z1)/2; xc=(X0+X1)/2
        if "mid" in p:
            tx,sx=(X1,X0) if fl else (X0,X1); s.text("MOTOR",(tx,(Y0+Y1)/2,zc-2),RY if fl else RYn,UP,4.6,"#3A1C00"); sg=-1 if fl else 1; ym=(Y0+Y1)/2
            s.face([(sx+sg*.12,ym-5,zc+3.6),(sx+sg*.12,ym+5,zc+3.6),(sx+sg*.12,ym+5,zc+8),(sx+sg*.12,ym-5,zc+8)],"#17181B",(sg,0,0))
            for d in (-2.3,2.3): s.disc((sx+sg*.12,ym+d,zc+5.8),'x',sg,1.3,"#E8E8E8",.15)
        else: s.text("MOTOR",(X1,(Y0+Y1)/2,zc-2),RY,UP,4.6,"#3A1C00")
        if not fl and "mid" not in p:
            for d in (4,8): s.face([(X1+.12,Y0+d,Z1-6),(X1+.12,Y0+d+2.4,Z1-6),(X1+.12,Y0+d+2.4,Z1-3.6),(X1+.12,Y0+d,Z1-3.6)],"#222222",(1,0,0))
        a,b=(Y0-13,Y0) if fl else (Y1,Y1+13)
        s.box(xc-2.3,a,zc-.9,xc+2.3,b,zc+.9,"#5A5E62"); s.box(xc-.9,a,zc-2.3,xc+.9,b,zc+2.3,"#5A5E62")
    elif k=="bush":
        xc=x*S; zc=z*P; s.cyl((xc,y*S+.2,zc),'y',1.2,3.7,c); s.cyl((xc,y*S+1.4,zc),'y',1.2,2.8,c,caps=False); s.cyl((xc,y*S+2.6,zc),'y',1.2,3.7,c)
    elif k=="axle":
        xc=x*S; zc=5.8; s.box(xc-2.3,Y0,zc-.9,xc+2.3,Y1,zc+.9,c); s.box(xc-.9,Y0,zc-2.3,xc+.9,Y1,zc+2.3,c)
    elif k=="tire":
        xc=x*S; zc=p["zc"]; y0=Y0+1.6; w=4.8; r0,r1=11.6,15.0; s.cyl((xc,y0,zc),'y',w,r1,c,caps=False,seg=48); s.fid+=1; base=s.fid; s.fid+=2
        for i in range(48):
            a0,a1=2*math.pi*i/48,2*math.pi*(i+1)/48; q=lambda r,a,yy:(xc+r*math.cos(a),yy,zc+r*math.sin(a)); keep=s.fid
            for n,(yy,sg) in enumerate(((y0,-1),(y0+w,1))): s.fid=base+n; s.face([q(r0,a0,yy),q(r1,a0,yy),q(r1,a1,yy),q(r0,a1,yy)],c,(0,sg,0),newid=False)
            m=(a0+a1)/2; s.fid=base+2; s.face([q(r0,a0,y0),q(r0,a0,y0+w),q(r0,a1,y0+w),q(r0,a1,y0)],mix(c,"#000000",.2),(-math.cos(m),0,-math.sin(m)),newid=False); s.fid=keep
    elif k=="stw":
        gx,gy=p["gold"]; s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(gx,gy)}); zc=(Z0+Z1)/2; yc=(Y0+Y1)/2; sg=1 if p["hole"]=="+x" else -1; xe=X1 if sg>0 else X0
        s.face([(xe+sg*.12,yc-2,zc-2),(xe+sg*.12,yc+2,zc-2),(xe+sg*.12,yc+2,zc+2),(xe+sg*.12,yc-2,zc+2)],"#17181B",(sg,0,0)); s.disc((xe+sg*.12,yc,zc),'x',sg,1.2,"#E8E8E8",.15)
        for yy,q in ((Y0,-1),(Y1,1)):
            s.face([(X0+4,yy+q*.12,zc-.5),(X0+4,yy+q*.12,zc+.5),(X1-4,yy+q*.12,zc+.5),(X1-4,yy+q*.12,zc-.5)],"#FFFFFF",(0,q,0))
            for xx in (X0+4,X1-4): s.disc((xx,yy,zc),'y',q,1.4,"#FFFFFF",.2)
    elif k=="batteryr":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+3,y)}); zc=(Z0+Z1)/2
        side_text(s,p,"BATTERY",4,"#222222","FB")
        for yy in (Y0+4,Y1-4): s.text("+",(X1,yy,zc),RY,UP,4,"#222222"); s.text("\u2013",(X0,yy,zc),RYn,UP,1.2,"#222222")
        s.text("+",(X1-4,Y1,zc),RXn,UP,4,"#222222"); s.text("\u2013",(X0+4,Y1,zc),RXn,UP,1.2,"#222222"); s.text("+",(X1-4,Y0,zc),RX,UP,4,"#222222"); s.text("\u2013",(X0+4,Y0,zc),RX,UP,1.2,"#222222")
        s.face([(X0+11,Y1+.12,zc-1.6),(X0+11,Y1+.12,zc+1.6),(X0+21,Y1+.12,zc+1.6),(X0+21,Y1+.12,zc-1.6)],"#33342F",(0,1,0))
    elif k=="apin":                                    # half pin in the beam, half axle for the wheel
        sg=p["side"]; xc=x*S; zc=z*P+5.8; a,b=sorted((y*S,y*S-sg*8)); s.cyl((xc,a,zc),'y',b-a,2.3,c); a,b=sorted((y*S,y*S+sg*8)); s.box(xc-2.3,a,zc-.9,xc+2.3,b,zc+.9,c); s.box(xc-.9,a,zc-2.3,xc+.9,b,zc+2.3,c)
    elif k=="axlex":
        zc=z*P+5.8; yc=y*S; s.box(X0,yc-2.3,zc-.9,X1,yc+2.3,zc+.9,c); s.box(X0,yc-.9,zc-2.3,X1,yc+.9,zc+2.3,c)
    elif k=="bushx":
        zc=z*P+5.8; s.cyl((x*S,y*S,zc),'x',1.2,3.7,c); s.cyl((x*S+1.2,y*S,zc),'x',1.2,2.8,c,caps=False); s.cyl((x*S+2.4,y*S,zc),'x',1.2,3.7,c)
    elif k=="cable2":                                  # smooth wire through the points in path, with an 11 mm plug at each end
        W=[np.array(q,float) for q in p["path"]]; ends=[]
        for e,n in ((W[0],W[1]),(W[-1],W[-2])):
            d=np.array([1. if n[0]>e[0] else -1.,0,0]); ends.append(e+d*11); s.box(*(np.minimum(e,e+d*11)-[0,1.4,1.4]),*(np.maximum(e,e+d*11)+[0,1.4,1.4]),"#202226")
        Q=[W[0],ends[0]]+W[1:-1]+[ends[1],W[-1]]; pts=[]
        for q0,q1,q2,q3 in zip(Q,Q[1:],Q[2:],Q[3:]):
            for t in np.linspace(0,1,10,endpoint=False): pts.append(.5*(2*q1+(q2-q0)*t+(2*q0-5*q1+4*q2-q3)*t*t+(3*q1-q0-3*q2+q3)*t**3))
        pts.append(ends[1]); rings=[]
        for i,q in enumerate(pts):
            T=pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]; T/=np.linalg.norm(T); U=np.cross(T,(0,1.,0)) if abs(T[2])>.95 else np.cross(T,(0,0,1.)); U/=np.linalg.norm(U); V=np.cross(U,T); rings.append([(q+1.25*(math.cos(a)*U+math.sin(a)*V),math.cos(a)*U+math.sin(a)*V) for a in np.linspace(0,2*math.pi,10,endpoint=False)])
        s.fid+=1
        for r0,r1 in zip(rings,rings[1:]):
            for j in range(10): (a,n),(b,m)=r0[j],r0[(j+1)%10]; s.face([a,b,r1[(j+1)%10][0],r1[j][0]],c,n+m,newid=False)
    elif k=="cable":
        A,B=np.array(p["a"],float),np.array(p["b"],float); L=np.linalg.norm(B-A); d=np.array([1.,0,0]); up=np.array([0,0,float(p["up"])])
        for e,sg in ((A,1),(B,-1)): s.box(*(np.minimum(e,e+sg*d*11)-[0,1.4,1.4]),*(np.maximum(e,e+sg*d*11)+[0,1.4,1.4]),"#202226")
        P0,P3=A+d*11,B-d*11; P1,P2=P0+d*L*.25+up,P3-d*L*.25+up; pts=[P0*(1-t)**3+3*P1*t*(1-t)**2+3*P2*t*t*(1-t)+P3*t**3 for t in np.linspace(0,1,41)]
        rings=[]
        for i,q in enumerate(pts):
            T=pts[min(i+1,40)]-pts[max(i-1,0)]; T/=np.linalg.norm(T); U=np.cross(T,(0,0,1.)); U/=np.linalg.norm(U); V=np.cross(U,T); rings.append([(q+1.25*(math.cos(a)*U+math.sin(a)*V),math.cos(a)*U+math.sin(a)*V) for a in np.linspace(0,2*math.pi,10,endpoint=False)])
        s.fid+=1
        for r0,r1 in zip(rings,rings[1:]):
            for j in range(10): (a,n),(b,m)=r0[j],r0[(j+1)%10]; s.face([a,b,r1[(j+1)%10][0],r1[j][0]],c,n+m,newid=False)
    elif k=="wheel":
        xc=x*S; zc=p.get("zc",5.8); y0=Y0+.4; s.cyl((xc,y0,zc),'y',2.4,12,c,seg=48); s.cyl((xc,y0+2.4,zc),'y',2.4,10.8,mix(c,"#000000",.2),caps=False,seg=48); s.cyl((xc,y0+4.8,zc),'y',2.4,12,c,seg=48)
        for yy,sg in ((y0,-1),(y0+7.2,1)):
            s.disc((xc,yy,zc),'y',sg,9.6,mix(c,"#FFFFFF",.12),seg=40)
            for i in range(6):
                a=math.pi/6+i*math.pi/3; s.disc((xc+6.4*math.cos(a),yy,zc+6.4*math.sin(a)),'y',sg,1.9,mix(c,"#000000",.6),.25)
            s.disc((xc,yy,zc),'y',sg,2.9,mix(c,"#000000",.12),.25)
        yy=Y0-.0 if p["side"]<0 else Y1-.0
        s.box(xc-2.3,yy-.4,zc-.9,xc+2.3,yy+.4,zc+.9,"#24262B"); s.box(xc-.9,yy-.4,zc-2.3,xc+.9,yy+.4,zc+2.3,"#24262B")
    elif k=="cross":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+1,y),(x,y+3),(x+1,y+3)}); side_text(s,p,"CROSSOVER",4,faces="FB"); side_text(s,p,"X",5,faces="LR")
    elif k=="wire":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),e})
        zc=(Z0+Z1)/2; fg="#FFFFFF"
        if dy>dx:
            for xx,sg in ((X0,-1),(X1,1)):
                s.face([(xx+sg*.12,Y0+4,zc-.5),(xx+sg*.12,Y0+4,zc+.5),(xx+sg*.12,Y1-4,zc+.5),(xx+sg*.12,Y1-4,zc-.5)],fg,(sg,0,0))
                for yy in (Y0+4,Y1-4): s.disc((xx,yy,zc),'x',sg,1.4,fg,.2)
        for yy,sg in ((Y0,-1),(Y1,1)) if dx>=dy else ():
            s.face([(X0+4,yy+sg*.12,zc-.5),(X0+4,yy+sg*.12,zc+.5),(X1-4,yy+sg*.12,zc+.5),(X1-4,yy+sg*.12,zc-.5)],fg,(0,sg,0))
            for xx in (X0+4,X1-4): s.disc((xx,yy,zc),'y',sg,1.4,fg,.2)
    elif k=="led":
        body=np.array([255,240,170.]) if p.get("lit") else rgb(c)
        s.box(X0,Y0,Z0,X1,Y1,Z1,body); studs(s,p,Z1,c,gold={(x,y),e}); zc=(Z0+Z1)/2
        for yy,sg,R in ((Y0,-1,RX),(Y1,1,RXn)):
            for cell,t in ((p["plus"],"+"),(p["minus"],"\u2013")): s.text(t,((cell[0]+.5)*S,yy,zc),R,UP,4.2 if t=="+" else 1.2,"#1B3A57")
        s.disc((X0,(Y0+Y1)/2,zc),'x',-1,3.1,"#FFF6C0" if p.get("lit") else "#FFFFFF",seg=28)
    elif k=="usb":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+1,y),(x,y+3),(x+1,y+3)}); zc=(Z0+Z1)/2
        s.text("\u2013",(X1,Y0+4,zc),RY,UP,1.3,"#222222"); s.text("+",(X1,Y1-4,zc),RY,UP,4,"#222222"); s.text("USB",(X1,(Y0+Y1)/2,zc),RY,UP,4,"#222222")
        s.face([(X0-.12,Y0+11.5,zc-1.6),(X0-.12,Y0+11.5,zc+1.6),(X0-.12,Y0+20.5,zc+1.6),(X0-.12,Y0+20.5,zc-1.6)],"#222222",(-1,0,0))
    elif k=="led4":
        on=p.get("lit"); lc=p.get("litc",[255,70,60] if p.get("both") else [120,255,140]); s.box(X0,Y0,Z0,X1,Y1,Z1,np.array(lc,float) if on else rgb(c)); studs(s,p,Z1,c,gold={(x,y),e}); zc=(Z0+Z1)/2
        for yy,sg,R in ((Y0,-1,RX),(Y1,1,RXn)):
            for cell,t in (() if p.get("both") else ((p["plus"],"+"),(p["minus"],"\u2013"))): s.text(t,((cell[0]+.5)*S,yy,zc),R,UP,5 if t=="+" else 1.4,"#0E2A3C")
            s.disc(((X0+X1)/2,yy,zc),'y',sg,3.0,"#FFFFFF",seg=28)
    elif k=="npn":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+1,y),(x,y+3),(x+1,y+3)}); zc=(Z0+Z1)/2; ink="#26300A"
        s.text("EMITTER",(X1,Y0+7.4,zc+1.8),RY,UP,2.7,ink); s.text("BASE",(X1,Y1-5.4,zc+1.8),RY,UP,2.7,ink); s.text("NPN",(X1,(Y0+Y1)/2,zc-2),RY,UP,3.4,ink)
        s.text("COLLECTOR",(X0,Y1-8.6,zc+1.8),RYn,UP,2.7,ink); s.text("X",(X0,Y0+4,zc+1.8),RYn,UP,2.7,ink); s.text("NPN",(X0,(Y0+Y1)/2,zc-2),RYn,UP,3.4,ink)
    elif k=="siren":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+1,y),(x,y+3),(x+1,y+3)}); zc=(Z0+Z1)/2
        s.text("+",(X0,Y1-4,zc),RYn,UP,4); s.text("\u2013",(X0,Y0+4,zc),RYn,UP,1.2); s.text("SIREN",(X0,(Y0+Y1)/2,zc),RYn,UP,4)
        s.text("SPKR",(X1,Y1-6.5,zc),RY,UP,3); s.text("\u2013",(X1,Y0+4,zc),RY,UP,1.2); s.text("SIREN",(X1,(Y0+Y1)/2-2,zc),RY,UP,3)
    elif k=="speaker":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); xc,yc=(X0+X1)/2+1.6,(Y0+Y1)/2
        for yy in (Y0+4,Y1-4): s.cyl((X0+4,yy,Z1),'z',1.7,2.45,GOLD,seg=16)
        s.cyl((xc,yc,Z1),'z',9.0,12.4,c,seg=44); s.disc((xc,yc,Z1+9),'z',1,10,"#3A3D42",.12,44); s.disc((xc,yc,Z1+9),'z',1,5,"#6A6E75",.24,32); side_text(s,p,"SPEAKER",4)
    elif k=="ldr":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),e},skip={(x+i,y+j) for i in range(dx) for j in range(dy)}-{(x,y),e}); xc,yc=(X0+X1)/2,(Y0+Y1)/2
        s.box(xc-3,yc-3,Z1,xc+3,yc+3,Z1+1.6,"#F4F1E6"); a=[(-2,-1.8),(2,-1.8),(2,-.6),(-2,-.6),(-2,.6),(2,.6),(2,1.8),(-2,1.8)]; zz=Z1+1.75
        for (u0,v0),(u1,v1) in zip(a,a[1:]):
            l,r,b,t=xc+min(u0,u1)-.22,xc+max(u0,u1)+.22,yc+min(v0,v1)-.22,yc+max(v0,v1)+.22; s.face([(l,b,zz),(r,b,zz),(r,t,zz),(l,t,zz)],"#C03A20",(0,0,1),newid=False)
        side_text(s,p,"SENSOR",4,faces="LR" if dx>dy else "FB")
    elif k=="resistor":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),e}); side_text(s,p,p["ohm"],5,faces="LR" if dx>dy else "FB")
    elif k=="rainbow":
        zc=(Z0+Z1)/2; q=(Y1-Y0)/4
        if p.get("lit"):
            for i,cc in enumerate(p.get("litc",("#FF4A4A","#FF4A4A","#4A86FF","#4A86FF"))): s.box(X0,Y0+i*q,Z0,X1,Y0+(i+1)*q,Z1,cc)
        else: s.box(X0,Y0,Z0,X1,Y1,Z1,c)
        studs(s,p,Z1,c,gold={(x,y),e}); a,b=(Y1-4,Y0+4) if p["plus"][1]>p["minus"][1] else (Y0+4,Y1-4)
        for xx,sg,R in ((X0,-1,RYn),(X1,1,RY)):
            s.text("+",(xx,a,zc),R,UP,5,"#0E2A3C"); s.text("\u2013",(xx,b,zc),R,UP,1.4,"#0E2A3C")
            if not p.get("lit"):
                for i,cc in enumerate(("#E23B3B","#F2B51D","#2E9A3F","#2C6BE0")): s.disc((xx,(Y0+Y1)/2-4.5+3*i,zc),'x',sg,1.3,cc,.15)
    elif k=="button":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),e},skip={(x+i,y+j) for i in range(dx) for j in range(dy)}-{(x,y),e})
        xc,yc=(X0+X1)/2,(Y0+Y1)/2; s.box(xc-3.2,yc-3.2,Z1,xc+3.2,yc+3.2,Z1+2.2,"#F4F4F2"); s.cyl((xc,yc,Z1+2.2),'z',1.0 if p.get("lit") else 2.2,1.9,"#4A4D50")
        side_text(s,p,"BUTTON",4,faces="LR" if dx>dy else "FB")
    elif k=="switch":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),e},skip={(x+i,y+j) for i in range(dx) for j in range(dy)}-{(x,y),e})
        xc,yc=(X0+X1)/2,(Y0+Y1)/2; a,b=((5.5,2.6) if dx>dy else (2.6,5.5)); s.box(xc-a,yc-b,Z1,xc+a,yc+b,Z1+1.6,"#F4F4F2")
        o=2 if p.get("on") else -2; ox,oy=((o,0) if dx>dy else (0,o)); s.box(xc+ox-1.2,yc+oy-1.2,Z1+1.6,xc+ox+1.2,yc+oy+1.2,Z1+4,"#4A4D50")
        side_text(s,p,"SWITCH",4,faces="LR" if dx>dy else "FB")
    elif k=="remote":
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x+1,y),(x,y+3),(x+1,y+3)},skip={(x+1,y+2)})
        cx,cy=(x+1.5)*S,(y+2.5)*S; s.box(cx-2,cy-3.2,Z1,cx+2,cy+3.2,Z1+7,"#17181B"); s.cyl((cx-3.6,cy,Z1+4),'x',1.6,2.4,"#7A2A3A")
        side_text(s,p,"REMOTE",4,faces="FB")
        for xx,R in ((X1,RY),(X0,RYn)):
            s.text("+",(xx,Y1-3.2,(Z0+Z1)/2),R,UP,3.4); s.text("\u2013",(xx,Y0+3.2,(Z0+Z1)/2),R,UP,1.0)
    elif k=="slopey":
        lo=p["low"]; ya,yb=(Y0,Y1) if lo<0 else (Y1,Y0); ym=yb-S if lo<0 else yb+S; lip=1.6
        s.face([(X0,ya,Z0),(X1,ya,Z0),(X1,ya,Z0+lip),(X0,ya,Z0+lip)],c,(0,lo,0)); s.face([(X0,ya,Z0+lip),(X1,ya,Z0+lip),(X1,ym,Z1),(X0,ym,Z1)],c,(0,lo*(Z1-Z0-lip),abs(ym-ya)))
        s.face([(X0,ym,Z1),(X1,ym,Z1),(X1,yb,Z1),(X0,yb,Z1)],c,(0,0,1)); s.face([(X0,yb,Z0),(X1,yb,Z0),(X1,yb,Z1),(X0,yb,Z1)],c,(0,-lo,0))
        for xx,q in ((X0,-1),(X1,1)): s.face([(xx,yb,Z0),(xx,yb,Z1),(xx,ym,Z1),(xx,ya,Z0+lip),(xx,ya,Z0)],c,(q,0,0))
        s.cyl(((X0+X1)/2,(ym+yb)/2,Z1),'z',1.7,2.45,c,seg=16)
    elif k in ("slope1","slope2"):
        lip=1.6; xm=X1-S
        fs=[([(X0,Y0,Z0),(X0,Y0,Z0+lip),(X0,Y1,Z0+lip),(X0,Y1,Z0)],(-1,0,0)),([(X0,Y0,Z0+lip),(xm,Y0,Z1),(xm,Y1,Z1),(X0,Y1,Z0+lip)],(-(Z1-Z0-lip),0,xm-X0)),
            ([(xm,Y0,Z1),(X1,Y0,Z1),(X1,Y1,Z1),(xm,Y1,Z1)],(0,0,1)),([(X1,Y0,Z0),(X1,Y1,Z0),(X1,Y1,Z1),(X1,Y0,Z1)],(1,0,0))]
        for a,n in fs: s.face(a,c,n)
        for yy,sg in ((Y0,-1),(Y1,1)): s.face([(X1,yy,Z0),(X1,yy,Z1),(xm,yy,Z1),(X0,yy,Z0+lip),(X0,yy,Z0)],c,(0,sg,0))
        for j in range(dy): s.cyl((X1-4,(y+j+.5)*S,Z1),'z',1.7,2.45,c,seg=16)
    elif k=="round":
        s.cyl(((X0+X1)/2,(Y0+Y1)/2,Z0),'z',Z1-Z0,7.8,c,seg=36); studs(s,p,Z1,c)
    elif k=="panel":
        s.box(X0,Y0,Z0,X1,Y1,Z0+2.4,c); s.box(X0+5.6,Y0,Z0+2.4,X1,Y1,Z1-2.4,c); s.box(X0,Y0,Z1-2.4,X1,Y1,Z1,c); studs(s,p,Z1,c)
    elif k=="batteryb":                                  # battery with the USB hole at the back and + on the left
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); studs(s,p,Z1,c,gold={(x,y),(x,y+3)}); side_text(s,p,"BATTERY",4,"#222222","LR"); zc=(Z0+Z1)/2
        for xx in (X0+4,X1-4): s.text("+",(xx,Y0,zc),RX,UP,3.6,"#222222"); s.text("\u2013",(xx,Y1,zc),RXn,UP,1.1,"#222222")
        s.text("+",(X0,Y0+4,zc),RYn,UP,3.6,"#222222"); s.text("\u2013",(X0,Y1-4,zc),RYn,UP,1.1,"#222222")
        s.face([(X1+.12,Y0+11,zc-1.6),(X1+.12,Y0+21,zc-1.6),(X1+.12,Y0+21,zc+1.6),(X1+.12,Y0+11,zc+1.6)],"#33342F",(1,0,0))
    elif k=="ledy":                                      # plain 1x4 light that lies across the build
        on=p.get("lit"); zc=(Z0+Z1)/2; s.box(X0,Y0,Z0,X1,Y1,Z1,np.array([255,240,170.]) if on else rgb(c)); studs(s,p,Z1,c,gold={(x,y),e})
        a,b=(Y1-4,Y0+4) if p["plus"][1]>p["minus"][1] else (Y0+4,Y1-4)
        for xx,sg,R in ((X0,-1,RYn),(X1,1,RY)):
            s.text("+",(xx,a,zc),R,UP,5,"#0E2A3C"); s.text("\u2013",(xx,b,zc),R,UP,1.4,"#0E2A3C"); s.disc((xx,(Y0+Y1)/2,zc),'x',sg,3.0,"#FFF6C0" if on else "#FFFFFF",seg=28)
    elif k=="r300":                                      # the Intro Kit's big motor: gold studs on the front edge, rod pointing up
        s.box(X0,Y0,Z0,X1,Y1,Z1,c); xc,yc=(X0+X1)/2+1.6,(Y0+Y1)/2
        for yy in (Y0+4,Y1-4): s.cyl((X0+4,yy,Z1),'z',1.7,2.45,GOLD,seg=16)
        s.cyl((xc,yc,Z1),'z',7.5,12.4,c,seg=44); s.disc((xc,yc,Z1+7.5),'z',1,10.2,"#F2F1EC",.12,44); s.cyl((xc,yc,Z1+7.5),'z',1.0,2.6,"#FFFFFF",seg=20)
        s.box(xc-2.3,yc-.9,Z1+8.5,xc+2.3,yc+.9,Z1+16,"#4A3428"); s.box(xc-.9,yc-2.3,Z1+8.5,xc+.9,yc+2.3,Z1+16,"#4A3428"); side_text(s,p,"BIG MOTOR",3.6,"#3A1C00")
    elif k=="coupler":
        (xc,yc),z0=p["at"],p["z0"]; s.cyl((xc,yc,z0),'z',16,3.7,c,seg=8); s.disc((xc,yc,z0+16),'z',1,2.3,mix(c,"#000000",.5),.12,12)
    elif k=="pin":
        (xc,yc),z0=p["at"],p["z0"]
        s.box(xc-2.3,yc-.9,z0-8,xc+2.3,yc+.9,z0,c); s.box(xc-.9,yc-2.3,z0-8,xc+.9,yc+2.3,z0,c); s.cyl((xc,yc,z0),'z',.9,3.1,c,seg=20); s.cyl((xc,yc,z0+.9),'z',7.3,2.45,c,seg=20)
    elif k=="fan":                                       # 7 curved blades on a hub, about 49 mm across
        (xc,yc),z0=p["at"],p["z0"]; s.cyl((xc,yc,z0+.2),'z',7.6,4.1,c,seg=28); s.disc((xc,yc,z0+7.8),'z',1,2.7,"#26282C" if p.get("empty") else "#1558C8",.12,20); zb=z0+3.6; N=12; col=mix(c,"#FFFFFF",.10)
        for b in range(7):
            t0=2*math.pi*b/7+p.get("spin",.2); up=[]; dn=[]
            for i in range(N+1):
                f=i/N; r=3.6+20.9*f; mid=t0+.62*f**1.7; hw=(1.5+5.1*math.sin(min(1,f*1.18)*math.pi*.62)*(1 if f<.86 else 1-2.6*(f-.86)))/r; tilt=1.7*(.4+.6*f)
                up.append((xc+r*math.cos(mid+hw),yc+r*math.sin(mid+hw),zb+tilt)); dn.append((xc+r*math.cos(mid-hw),yc+r*math.sin(mid-hw),zb-tilt))
            for sg in (1,-1):
                s.fid+=1
                for i in range(N): s.face([dn[i],dn[i+1],up[i+1],up[i]],col,(0,0,sg),newid=False)
    elif k=="curve":                                     # curved slope 1x6: tall end with 2 studs at low x, sweeping down to high x
        N=14; T=[(X0+2*S+(X1-X0-2*S)*i/N,Z1-(Z1-Z0-1.6)*(i/N)**1.8) for i in range(N+1)]; top=[(X0,Z1)]+T
        s.fid+=1
        for (a,za),(b,zb) in zip(top,top[1:]): s.face([(a,Y0,za),(b,Y0,zb),(b,Y1,zb),(a,Y1,za)],c,(za-zb,0,b-a),newid=False)
        s.face([(X0,Y0,Z0),(X0,Y0,Z1),(X0,Y1,Z1),(X0,Y1,Z0)],c,(-1,0,0)); s.face([(X1,Y0,Z0),(X1,Y1,Z0),(X1,Y1,Z0+1.6),(X1,Y0,Z0+1.6)],c,(1,0,0))
        for yy,sg in ((Y0,-1),(Y1,1)):
            s.fid+=1
            for (a,za),(b,zb) in zip(top,top[1:]): s.face([(a,yy,Z0),(b,yy,Z0),(b,yy,zb),(a,yy,za)],c,(0,sg,0),newid=False)
        for i in (0,1): s.cyl(((x+i+.5)*S,(Y0+Y1)/2,Z1),'z',1.7,2.45,c,seg=16)
    elif k=="band":
        if p.get("icon"): pts=[(16*math.cos(2*math.pi*i/120),16*math.sin(2*math.pi*i/120)+16,math.cos(2*math.pi*i/120),math.sin(2*math.pi*i/120)) for i in range(120)]
        else: pts=band_path(p.get("cs"))
        y0,y1=y*S+3.0,y*S+5.0; t=1.7; s.fid+=1; base=s.fid; s.fid+=2
        n=len(pts)
        for i in range(n):
            a,b=pts[i],pts[(i+1)%n]
            if abs(a[0]-b[0])+abs(a[1]-b[1])<1e-6: continue
            oa=(a[0]+t*a[2],a[1]+t*a[3]); ob=(b[0]+t*b[2],b[1]+t*b[3]); nm=(a[2]+b[2],0,a[3]+b[3]); keep=s.fid
            s.fid=base; s.face([(oa[0],y0,oa[1]),(oa[0],y1,oa[1]),(ob[0],y1,ob[1]),(ob[0],y0,ob[1])],c,nm,newid=False)
            s.fid=base+1
            for yy,sg in ((y0,-1),(y1,1)): s.face([(a[0],yy,a[1]),(oa[0],yy,oa[1]),(ob[0],yy,ob[1]),(b[0],yy,b[1])],c,(0,sg,0),newid=False)
            s.fid=base+2; s.face([(a[0],y0,a[1]),(a[0],y1,a[1]),(b[0],y1,b[1]),(b[0],y0,b[1])],mix(c,"#000000",.25),(-nm[0],0,-nm[2]),newid=False); s.fid=keep

class Cam:
    def __init__(s,az,el):
        a,e=math.radians(az),math.radians(el)
        s.c=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); f=-s.c
        s.r=np.cross(f,(0,0,1)); s.r/=np.linalg.norm(s.r); s.u=np.cross(s.r,f)
    def pj(s,p): p=np.asarray(p,float); return np.array([p@s.r,p@s.u,p@s.c])
# az: direction the viewer stands. 180=front(-x), 90=driver's right(+y), 0=rear
VIEWS={"FR":Cam(137,32),"FL":Cam(222,32),"RR":Cam(43,32),"RL":Cam(-43,32),"R":Cam(100,14),"TOP":Cam(140,58)}

def raster(parts,cam,mn,mx,k,w,h,s=None,V=None):
    if s is None:
        s=Scene()
        for i,p in enumerate(parts): s.cur=i+1; add(s,p)
        V=np.array([[cam.pj(q) for q in t[:3]] for t in s.tris])
    col=np.zeros((h,w,3)); zb=np.full((h,w),-1e9); fid=np.zeros((h,w),int); pid=np.zeros((h,w),int)
    L=cam.c*.55+cam.u*.75-cam.r*.35; L/=np.linalg.norm(L)
    for (a,b,c,color,n,f,pp,tx,uv,bias),v in zip(s.tris,V):
        if n@cam.c<=1e-6: continue
        q=np.stack([(v[:,0]-mn[0])*k,(mx[1]-v[:,1])*k],1)
        x0,y0=np.floor(q.min(0)).astype(int); x1,y1=np.ceil(q.max(0)).astype(int)+1
        x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,w),min(y1,h)
        if x0>=x1 or y0>=y1: continue
        d=(q[1,0]-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(q[1,1]-q[0,1])
        if abs(d)<1e-9: continue
        X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
        w1=((X-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(Y-q[0,1]))/d; w2=((q[1,0]-q[0,0])*(Y-q[0,1])-(X-q[0,0])*(q[1,1]-q[0,1]))/d; w0=1-w1-w2
        m=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6); z=w0*v[0,2]+w1*v[1,2]+w2*v[2,2]
        m&=z>zb[y0:y1,x0:x1]+1e-6
        if tx is not None:
            U=(w0*uv[0][0]+w1*uv[1][0]+w2*uv[2][0]).clip(0,.999); T=(w0*uv[0][1]+w1*uv[1][1]+w2*uv[2][1]).clip(0,.999)
            m&=tx[(T*tx.shape[0]).astype(int),(U*tx.shape[1]).astype(int)]>128
            col[y0:y1,x0:x1][m]=color; continue
        sh=.62+.42*max(0,n@L); cc=np.minimum(255,color*sh)
        col[y0:y1,x0:x1][m]=cc; zb[y0:y1,x0:x1][m]=z[m]; fid[y0:y1,x0:x1][m]=f; pid[y0:y1,x0:x1][m]=pp
    return col,pid,fid
def render(parts,view="FR",width=1500,new=(),pad=6,frame=None,ss=2,glow=True,height=None):
    """returns (RGBA image, project function mm->px)"""
    s=Scene()
    for i,p in enumerate(parts): s.cur=i+1; add(s,p)
    cam=VIEWS[view] if isinstance(view,str) else view
    V=np.array([[cam.pj(q) for q in t[:3]] for t in s.tris])
    if frame is not None:
        fs=Scene(); [add(fs,p) for p in frame]; W=np.array([[cam.pj(q) for q in t[:3]] for t in fs.tris])
    else: W=V
    mn=W[...,:2].reshape(-1,2).min(0)-pad; mx=W[...,:2].reshape(-1,2).max(0)+pad
    k=width*ss/(mx[0]-mn[0]); w=width*ss; h=int((mx[1]-mn[1])*k)
    col,pid,fid=raster(None,cam,mn,mx,k,w,h,s,V)
    e=np.zeros((h,w),bool)
    dx=fid[:,1:]!=fid[:,:-1]; dy=fid[1:]!=fid[:-1]; e[:,1:]|=dx; e[1:]|=dy
    t=max(1,round(ss*width/1500)); E=Image.fromarray((e*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2*t-1 if t>1 else 3)); E=np.array(E)>0
    gl=[i+1 for i,p in enumerate(parts) if p["kind"]=="panel"]
    if gl and len(gl)<len(parts):
        rest=[p for p in parts if p["kind"]!="panel"]; bg=raster(rest,cam,mn,mx,k,w,h); m=np.isin(pid,gl)
        und=np.where(bg[1][...,None]>0,bg[0],255.); col[m]=.38*col[m]+.62*und[m]
    col[E&(pid>0)]=(25,25,28); a=(pid>0)|E
    out=np.dstack([col,a*255.]).clip(0,255).astype(np.uint8)
    im=Image.fromarray(out,"RGBA")
    if new and glow:
        M=np.isin(pid,[i+1 for i in new]); small=Image.fromarray((M*255).astype(np.uint8)).resize((w//2,h//2))
        g=small.filter(ImageFilter.MaxFilter(2*max(2,round(width*ss/900))+1)).resize((w,h)); G=(np.array(g)>128)&~M
        arr=np.array(im); arr[G]=(20,140,245,255); im=Image.fromarray(arr,"RGBA")
    im=im.resize((width,h//ss),Image.LANCZOS)
    return im,(lambda q:((cam.pj(q)[0]-mn[0])*k/ss,(mx[1]-cam.pj(q)[1])*k/ss))
if __name__=="__main__":
    import sys,time
    from car import PARTS
    v,out=sys.argv[1],sys.argv[2]; t=time.time(); ps=[p for p in PARTS if not p.get("bench")]
    im,_=render(ps,v,900); bg=Image.new("RGB",im.size,"white"); bg.paste(im,mask=im.split()[3]); bg.save(out); print(v,im.size,round(time.time()-t,1),"s")
