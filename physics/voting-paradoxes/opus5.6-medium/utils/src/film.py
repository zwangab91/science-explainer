"""The film: at(t) gives the 3D scene and the drawing on top of it for any moment t (seconds)."""
import numpy as np, skia, os
from functools import lru_cache
from engine import *
from times import T,D,END,FPS,NF
FT=lambda n:skia.Typeface.MakeFromFile(f"{R}/inputs/fonts/{n}.ttf")
FR,FI,IN,IB=FT("Fraunces-600"),FT("Fraunces-500i"),FT("Inter-500"),FT("Inter-700")
W,H=1920,1080
GOLD=(255,206,110); WHITE=(250,244,234); GREY=(186,178,168)
DC=dict(pizza=(.60,.09,.05),burger=(.05,.34,.22),sushi=(.07,.17,.46),taco=(.86,.56,.07),noodles=(.36,.12,.44))
UI=dict(pizza=(240,108,84),burger=(96,206,150),sushi=(120,168,250),taco=(250,196,84),noodles=(206,140,232))
NAME=dict(pizza="Pizza",burger="Burger",sushi="Sushi",taco="Tacos",noodles="Noodles")
COAT=dict(ana=(.88,.83,.74),ben=(.13,.15,.19),cleo=(.60,.17,.23)); FR3=("ana","ben","cleo")
def cl(x,a=0.,b=1.): return min(max(x,a),b)
def ss(a,b,x): x=cl((x-a)/(b-a)); return x*x*(3-2*x)
def win(t,a,b,f=.3): return ss(a,a+f,t)*(1-ss(b-f,b,t))
def mix(a,b,k): return np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
def track(t,keys,dur=.7):
    """slide through (time, position) stops"""
    p=np.array(keys[0][1],float)
    for a,q in keys[1:]: p=mix(p,q,ss(a,a+dur,t))
    return p
def hop(t,keys,h=.38,step=1.15,dur=.34):
    """hop through (time, position) stops. returns position, height, squash"""
    p=np.array(keys[0][1],float); z=0; sq=1
    for a,q in keys[1:]:
        q=np.array(q,float); d=np.linalg.norm(q-p)
        if d<1e-6 or t<a: continue
        n=max(1,int(np.ceil(d/step))); u=(t-a)/dur
        if u>=n: 
            w=(u-n)*dur; sq=1-.13*np.exp(-w*9)*np.cos(w*26) if w<.6 else 1; p=q; z=0; continue
        k=int(u); f=u-k; e=f*f*(3-2*f)*.4+f*.6; p0=p+(q-p)*k/n; p1=p+(q-p)*(k+1)/n; p=mix(p0,p1,e); z=h*4*f*(1-f); sq=1+.10*(4*f*(1-f)-.35); return p,z,sq
    return p,z,sq
def bounce(t,a,h=.3,dur=.36,n=1):
    u=(t-a)/dur
    if u<0: return 0,1
    if u<n: f=u%1; return h*4*f*(1-f),1+.1*(4*f*(1-f)-.35)
    w=(u-n)*dur; return 0,(1-.12*np.exp(-w*9)*np.cos(w*26) if w<.6 else 1)
def person(S,k,p,z=0,sq=1,rz=0,s=1.15,coat=None,rx=0,ry=0): S.add(k,X((p[0],p[1],(p[2] if len(p)>2 else 0)+z),(s/np.sqrt(sq),s/np.sqrt(sq),s*sq),rz=rz,rx=rx,ry=ry),coat if coat is not None else COAT.get(k,(.5,.5,.5)))
def face(p,q): return np.arctan2(q[0]-p[0],-(q[1]-p[1]))
def lights_bg(S,seed=1,y=26,n=26,zz=(2,11),xw=26,g=1.):
    r=np.random.default_rng(seed)
    for i in range(n):
        c=np.array([(1,.55,.18),(1,.66,.32),(1,.42,.14)][r.integers(3)])*r.uniform(1.2,4.5)*g; S.add("bulb",X((r.uniform(-xw,xw),y+r.uniform(-3,8),r.uniform(*zz)),r.uniform(.10,.22)),tuple(c),1)
WARM=(.085,.075,.085,.016,.012,.011,.02,.015,.01)
# ---------------------------------------------------------------- drawing
def col(c,a=1.): return skia.Color(int(c[0]),int(c[1]),int(c[2]),int(255*cl(a)))
def text(cv,s,x,y,size,c=WHITE,a=1.,f=None,al="c",shadow=True):
    if a<=.004: return
    ft=skia.Font(f or IN,size); ft.setSubpixel(True); w=ft.measureText(s); x0=x-(w/2 if al=="c" else w if al=="r" else 0)
    if shadow: cv.drawString(s,x0,y+2,ft,skia.Paint(AntiAlias=True,Color=col((0,0,0),a*.85),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,size*.13+2)))
    cv.drawString(s,x0,y,ft,skia.Paint(AntiAlias=True,Color=col(c,a))); return w
def poly(cv,P,c,a,blur=0):
    if a<=.004 or len(P)<3: return
    p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in P],True); q=skia.Paint(AntiAlias=True,Color=col(c,a))
    if blur: q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    cv.drawPath(p,q)
def pr(S,p): x,y,z=S.proj(p); return x*W,y*H
def ground(cv,S,C,w,k,c=GOLD,a=1.,head=True,z=.012,glow=True):
    """an arrow lying on the table along the centre line C (n x 2), drawn up to fraction k"""
    C=np.asarray(C,float); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); tot=s[-1]*cl(k); hl=w*3.4 if head else 0
    if tot<hl+.02 or a<=0: return
    u=np.linspace(0,tot-hl,40); q=np.stack([np.interp(u,s,C[:,i]) for i in(0,1)],1); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; n=np.stack([-d[:,1],d[:,0]],1)*w/2
    tip=np.array([np.interp(tot,s,C[:,i]) for i in(0,1)]); e=q[-1]; m=n[-1]*3.1
    P=list(q+n)+([e+m,tip,e-m] if head else [])+list((q-n)[::-1]); P=[pr(S,(x,y,z)) for x,y in P]
    if glow: poly(cv,P,c,a*.55,14)
    poly(cv,P,c,a*.95)
def arc(p,q,b,n=60,t0=0,t1=1):
    p,q=np.array(p,float),np.array(q,float); m=(p+q)/2; d=q-p; c=m+np.array([-d[1],d[0]])*b; u=np.linspace(t0,t1,n)[:,None]; return (1-u)**2*p+2*u*(1-u)*c+u*u*q
def pill(cv,x,y,w,h,c,a): cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h),h/2,h/2),skia.Paint(AntiAlias=True,Color=col(c,a)))
def strip(cv,a,top=820,dk=.8):
    if a<=.004: return
    p=skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,top),skia.Point(0,H)],[skia.Color(8,5,3,0),skia.Color(8,5,3,int(255*dk*a))])); cv.drawRect(skia.Rect.MakeXYWH(0,top,W,H-top),p)
def tag(cv,s,x,y,size,c,a,f=None):
    if a<=.004: return
    w=skia.Font(f or IN,size).measureText(s); pill(cv,x,y-size*.33,w+size*1.1,size*1.55,(14,9,6),.72*a); text(cv,s,x,y,size,c,a,f,shadow=False)
def caption(cv,s,a,y=1000,size=34,c=WHITE,f=None): text(cv,s,W/2,y,size,c,a,f)
# ================================================================ 1. dinner table
def table_lights(S,k=1.): S.light((-5,-3.5,7.5),(0,.6,0),2.6,2.6,(34*k,25*k,16.5*k),1.5); S.light((6,6,4.5),(0,0,.3),3,2,(9*k,11*k,16*k),0)
LEFT,RIGHT=(-1.55,-.35),(1.55,-.35)
def s_dinner(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); a1,a2,a3,a4,a5,a6,a7,a8,a9=[T[f"a{i}"] for i in range(1,10)]
    tri=dict(pizza=(-2.25,-.9),sushi=(2.25,-.9),taco=(0,2.6))
    dk=dict(pizza=[(0,(-2.3,-.35)),(a3-.55,LEFT),(a4-.5,(-4.6,3.0)),(a5-.1,(0,-.55)),(a6-.35,LEFT),(a8+.1,tri["pizza"])],
            sushi=[(0,(0,-.35)),(a3-.55,RIGHT),(a4-.5,LEFT),(a5-.1,(-2.7,2.4)),(a6-.35,(0,4.6)),(a8+.1,tri["sushi"])],
            taco=[(0,(2.3,-.35)),(a3-.55,(4.6,3.0)),(a4-.5,RIGHT),(a5-.1,(2.7,2.4)),(a6-.35,RIGHT),(a8+.1,tri["taco"])])
    pos={k:track(t,v,.75) for k,v in dk.items()}; Y=1.35
    mid=dict(ana=(-.42,.20),ben=(.44,.24),cleo=(0,-.50))
    hk=dict(ana=[(0,(-1.7,Y)),(a3+.75,(-2.05,Y)),(a5+.0,(-1.15,Y)),(a6-.3,(-1.5,Y)),(a8+.35,mid["ana"])],
            ben=[(0,(0,Y)),(a3+.95,(1.5,Y)),(a4+.7,(-1.0,Y)),(a5+.15,(0,Y+.1)),(a7-.15,(1.0,Y)),(a8+.45,mid["ben"])],
            cleo=[(0,(1.7,Y)),(a3+.85,(-1.0,Y)),(a4+.9,(1.55,Y)),(a5+.1,(1.15,Y)),(a7-.05,(2.1,Y)),(a8+.55,mid["cleo"])])
    wins=dict(pizza=[a3+1.75,a5+3.0],sushi=[a4+1.75],taco=[a7+.45])
    for k,p in pos.items():
        z,sq=0,1
        for w in wins[k]:
            q=bounce(t,w,.28); z+=q[0]; sq*=q[1]
        S.add(k,X((p[0],p[1],z),(1/np.sqrt(sq),1/np.sqrt(sq),sq),rz=dict(pizza=.25,sushi=-.12,taco=.12)[k]))
    for i,k in enumerate(FR3):
        p,z,sq=hop(t,hk[k]); look=(p[0]*.35,-3.2)
        if a8+.9<t: c=np.mean(list(mid.values()),0); look=c
        r=face(p,look); r+=.22*np.sin(t*1.1+i*2.1)*(z==0)
        person(S,k,p,z,sq,r)
    lights_bg(S); table_lights(S,.35+.65*ss(0,2.2,t))
    # camera
    P=mix((-2.6,-3.9,1.55),(-.5,-7.6,2.7),ss(0,a2+.8,t)); Q=mix((-1.6,-.1,.35),(0,.5,.55),ss(0,a2+.8,t))
    P=mix(P,(.5,-7.3,2.9),ss(a3,a7,t)); k=ss(a8,a9+1.4,t); P=mix(P,(0,-5.4,8.4),k); Q=mix(Q,(0,.55,0),k)
    S.look(P,Q,34,.055*(1-.6*k),np.linalg.norm(np.array(P)-(0,-.1,.4)) if k==0 else None)
    def draw(cv):
        o=win(t,.35,3.35,.5); cv.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=col((8,5,3),o*.55)))
        text(cv,"Voting Paradoxes",W/2,560,150,WHITE,o,FR); text(cv,"Can a fair vote have no winner?",W/2,640,46,GOLD,o*ss(.9,1.5,t),FI)
        def duel(a,b,t0,t1,n1,n2,la,lb,tn=None):
            o=win(t,t0,t1)
            if o<=0: return
            for d,n,x in((a,n1,la),(b,n2,lb)):
                q=pr(S,(pos[d][0],pos[d][1]-1.05,0)); w=ss(tn or t0+1.4,(tn or t0+1.4)+.4,t); win_=n==2
                text(cv,NAME[d],q[0],q[1]+58,50,mix(WHITE,GOLD if win_ else GREY,w),o,FR); text(cv,str(n),q[0],q[1]+150,96,GOLD if win_ else GREY,o*w,FR)
        duel("pizza","sushi",a3-.1,a4-.45,2,1,LEFT,RIGHT); duel("sushi","taco",a4+.1,a5-.15,2,1,LEFT,RIGHT); duel("pizza","taco",a6+.1,a8,1,2,LEFT,RIGHT,a7+.45)
        o=win(t,a5+.5,a6-.4); text(cv,"Pizza  beats  sushi  beats  tacos",W/2,960,54,GOLD,o,FR)
        o=1; g={k:np.array(v) for k,v in tri.items()}
        for i,(x,y) in enumerate((("pizza","sushi"),("sushi","taco"),("taco","pizza"))):
            u=g[y]-g[x]; u=u/np.linalg.norm(u); ground(cv,S,arc(g[x]+u*1.12,g[y]-u*1.12,-.27),.13,ss(a8+1.2+.55*i,a8+1.9+.55*i,t)*1.0)
        text(cv,"each arrow: “beats, two to one”",W/2,1030,34,WHITE,ss(a9-.2,a9+.3,t))
    return S,draw
# ================================================================ 2. the endless staircase
ST=[(0,0)]
for dx,dy,n in((-1,0,2),(0,-1,2),(1,0,5),(0,1,5)):
    for _ in range(n): ST.append((ST[-1][0]+dx,ST[-1][1]+dy))
NS=14; RISE=3/NS
def sp(i):  # block i, for any i: the far end (14) lines up with the start (0) as seen along (1,1,1)
    k,j=divmod(i,NS); return np.array([ST[j][0]+3*k,ST[j][1]+3*k,j*RISE+3*k],float)
LAND=dict(taco=0,sushi=4,pizza=9)
def climb(t,b):
    K=[(b["b2"]+.05,0,4,1.75),(b["b3"]+.05,4,9,1.75),(b["b4"]+.05,9,14,2.0)]; s=0
    for a,p,q,d in K: s=p+(q-p)*cl((t-a)/d) if t>=a else s
    a=b["b5"]-.35
    if t>a: s=14+14*min((t-a)/(b["b6"]-.65-a),1)   # one more full lap, faster, done before the dolls stop
    return s
def s_stairs(t):
    S=Scene(); S.sky=(.75,.70,.72,.60,.52,.56,.42,.36,.42,.035,.105,.135); b=T; turn=ss(b["b6"]+2.4,b["b7"]+3.4,t)
    S.light((-14,-30,60),(0,0,0),16,16,(26,22,17)); s=climb(t,b); stop=t>b["b6"]-.6
    if stop: s=14
    for i in range(1,NS+1):
        p=sp(i) ; d={v:k for k,v in LAND.items()}.get(i%NS); c=(.90,.80,.70) if not d else tuple(mix((.9,.8,.7),DC[d],.42)); S.add("step",X(p),c)
    S.add('step',X(sp(0)),tuple(mix((.9,.8,.7),DC['taco'],.42)))
    def inner(i): j=i%NS; q=np.array(ST[j] if j else ST[0],float); c=np.array([.5,.5]); u=c-q; return np.sign(u)*.2 if j not in LAND.values() else np.sign(u)*.24
    for k,i in LAND.items():
        for q in ([sp(NS),sp(0)] if i==0 else [sp(i)]): o=-inner(i); S.add(k,X((q[0]+o[0]*.62,q[1]+o[1]*.62,q[2]+.25),.36,rz=.8))
    for m,k in enumerate(("cleo","ben","ana")):
        u=s-m
        if u<0: u=u+NS
        i=int(np.floor(u+1e-6)); f=u-i; f=cl((f-.12)/.76); lap=(i//NS) if i>NS else 0; i0=i-lap*NS
        if i0==0: i0=NS   # the near copy of the joined step, never the far one hidden behind it
        if i0==NS and f>0: pass
        A=sp(i0); B=sp(i0+1); A[:2]+=inner(i0); B[:2]+=inner(i0+1); e=f*f*(3-2*f); p=mix(A,B,e); z=.25+.26*4*f*(1-f)*1.0; dr=B-A
        r=np.arctan2(dr[0],-dr[1]) if f>0 or not stop else np.arctan2(dr[0],-dr[1])
        person(S,k,p,z,1+.10*(4*f*(1-f)-.3)*(f>0),r,.60)
    az=np.radians(45)+turn*np.radians(62); el=np.arcsin(1/np.sqrt(3))*(1-turn)+turn*np.radians(13); c=mix((.55,.55,1.28),(.7,.6,1.35),turn); d=np.array([np.cos(az)*np.cos(el),np.sin(az)*np.cos(el),np.sin(el)])
    c=c+np.array([0,0,.0]); S.look(c+d*60,c,0,ortho=6.0-.35*ss(b["b1"],b["b5"],t)+.8*turn)
    def draw(cv):
        nm={"b2":("Sushi beats tacos","sushi",4),"b3":("Pizza beats sushi","pizza",9),"b4":("Tacos beat pizza","taco",14)}
        for k,(s_,d,i) in nm.items():
            t0=T[k]+.5; t1={"b2":T["b3"],"b3":T["b4"],"b4":T["b5"]+.2}[k]; o=win(t,t0,t1)
            text(cv,s_,W/2,955,62,WHITE,o,FR); text(cv,"two to one: one step up",W/2,1010,34,(255,236,200),o)
        text(cv,"looks closed…",W/2,985,40,WHITE,win(t,T["b6"]+.3,T["b6"]+2.6),FI)
        q0,q1=pr(S,sp(14)+(0,.5,0)),pr(S,sp(0)+(0,0,.25)); o=ss(T["b7"]+3.3,T["b7"]+3.8,t)*(1-ss(T["c1"]-.75,T["c1"]-.45,t)); text(cv,"No order fits: tacos would have to be both the bottom and the top",W/2,1000,42,WHITE,o,FI)
    return S,draw
# ================================================================ 3. three tidy lists
LIST=dict(ana=("pizza","sushi","taco"),ben=("sushi","taco","pizza"),cleo=("taco","pizza","sushi"))
def s_lists(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); c=T; cx=dict(ana=-3.85,ben=-.1,cleo=3.65)
    show=ss(c["c2"]-.9,c["c2"]+.3,t); PA=[("pizza","sushi",("ana","cleo"),c["c3"],c["c4"]),("sushi","taco",("ana","ben"),c["c4"],c["c5"]),("taco","pizza",("ben","cleo"),c["c5"],c["c6"])]
    on={k:0. for k in FR3}; pc=None
    for a,b_,who,t0,t1 in PA:
        o=win(t,t0+(1.6 if a=="pizza" else .9),t1-.05,.25)
        for k in who: on[k]=max(on[k],o)
        if o>0: pc=(a,o)
    if t>c["c6"]:
        u=(t-c["c6"]-.1)/.62
        if u>0 and t<c["d1"]-.3:
            a,b_,who,_,_=PA[int(u)%3]; f=u%1; o=ss(0,.15,f)*(1-ss(.85,1,f)); pc=(a,o)
            for k in who: on[k]=o
    hi=max(on.values())
    for k in FR3:
        x=cx[k]; q=mix((x*.36,.3),(x-1.25,-.15),show); p,z,sq=hop(t,[(0,(x*.36,.3)),(c["c2"]-.8,(x-1.25,-.15))]); z2=0
        for a,b_,who,t0,t1 in PA:
            if k in who: w=bounce(t,t0+(2.2 if a=="pizza" else 1.1)+.12*FR3.index(k),.22); z2+=w[0]; sq*=w[1]
        person(S,k,p,z+z2,sq,.12*np.sin(t+x)+(.25 if show>.5 else 0),1.22)
        for j in range(3):   # third, second, first from left to right
            tt=c["c2"]-.55+.13*j+.2*FR3.index(k); r=ss(tt,tt+.5,t); d=LIST[k][2-j]; hh=.36*(j+1); X0=x-.42+.92*j
            S.add("block",X((X0,.1,hh*r-.5*1.0-.01+ (0)),(.88,1.1,1.0)),(1,1,1))
            r2=ss(c["c2"]+1.45+(2-j)*.75,c["c2"]+1.95+(2-j)*.75,t) ; zz=0
            for a,b_,who,t0,t1 in PA:
                if k in who and d==a: w=bounce(t,t0+.35,.25); zz+=w[0]
                if k in who and d==b_: w=bounce(t,t0+.75,.10); zz+=w[0]
            if r2>0: S.add(d,X((X0,.1,hh+zz+.9*(1-r2)),.50*(.3+.7*r2),rz=.2))
        if on[k]>.05 and pc: S.add("ring",X((p[0],p[1],.004),(.50*on[k],.50*on[k],1)),tuple(np.array(UI[pc[0]])/255*.95),1)
        lit=.20+1.05*(on[k] if hi>0 else 0) if hi>0 else .72; lit=.72+(lit-.72)*(hi if hi>0 else 0)
        S.light((x-.6,-1.2,6.2),(x+.05,0,.4),.8,.8,tuple(np.array((150,112,76))*lit),9)
    S.light((8,-7,6),(0,0,.3),4,2,(5,6.5,10)); lights_bg(S,2)
    k=ss(c["c2"]-1.0,c["c2"]+1.6,t); P=mix((.7,-5.6,1.7),(-.2,-11.2,3.7),k); P=P+np.array([.7*np.sin((t-c["c2"])*.10),0,0]); Q=mix((0,.3,.75),(-.05,0,.55),k); S.look(P,Q,34,.05)
    def draw(cv):
        o=win(t,c["c2"]+1.2,c["c3"]-.1)
        for k in FR3:
            q=pr(S,(cx[k]-1.25,-.75,0)); text(cv,k.capitalize(),q[0],q[1]+34,42,WHITE,ss(c["c2"]+.3,c["c2"]+.8,t)*(1-ss(c["d1"]-.7,c["d1"]-.4,t)),FR)
            for j,w in enumerate(("3rd","2nd","1st")): q=pr(S,(cx[k]-.42+.92*j,-.62,0)); text(cv,w,q[0],q[1]+26,28,GOLD if j==2 else GREY,ss(c["c2"]+1.3,c["c2"]+1.7,t)*(1-ss(c["d1"]-.7,c["d1"]-.4,t)),IB)
        for a,b_,who,t0,t1 in PA:
            o=win(t,t0+.15,t1-.05); text(cv,f"{NAME[a]} over {NAME[b_].lower()}",W/2,880,64,UI[a],o,FR); text(cv," + ".join(x.capitalize() for x in who),W/2,942,40,WHITE,o*ss(t0+(1.6 if a=="pizza" else .9),t0+(1.9 if a=="pizza" else 1.2),t))
        if pc and t>c["c6"]:
            a=[p for p in PA if p[0]==pc[0]][0]; text(cv,f"{NAME[a[0]]} over {NAME[a[1]].lower()}:  "+" + ".join(x.capitalize() for x in a[2]),W/2,890,54,UI[a[0]],pc[1],FR)
        text(cv,"Described by the Marquis de Condorcet, France, 1785",W/2,1010,34,WHITE,win(t,c["c7"]+.4,c["d1"]-.45))
    return S,draw
# ================================================================ 4. whoever sets the order
RUN=[("pizza","sushi","taco","d3"),("sushi","taco","pizza","d4"),("taco","pizza","sushi","d5")]
def s_order(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); d=T; A,B,C_,E_=(-3.7,1.15),(-3.7,-1.15),(-.1,-1.15),(3.5,0); wait=(-.1,1.15); keys={k:None for k in DC}; z={};ev=[]
    keys=dict(pizza=[(0,(-2.2,-.9))],sushi=[(0,(0,-.9))],taco=[(0,(2.2,-.9))]); hops={k:[] for k in keys}; lift=[]
    for n,(a,b_,c,l) in enumerate(RUN):
        t0=T[l]; s=T["d2"]+.2 if n==0 else t0-.45
        keys[a].append((s,A));keys[b_].append((s,B));keys[c].append((s,wait)); lift+=[(b_,s,1.5),(c,s,.6)]; e=.95 if n else .75
        keys[a].append((t0+e,C_));keys[b_].append((t0+e,(-8.2,-2.9))); keys[c].append((t0+e+1.0,E_)); hops[a].append(t0+e-.4); hops[c].append(t0+e+.65); hops[c].append(t0+e+1.75); ev.append((t0,e,a,b_,c))
    for k,v in keys.items():
        p=track(t,v,.6); zz=0;sq=1
        for q_,s_,h_ in lift:
            if q_==k: zz+=h_*np.sin(np.pi*ss(s_,s_+.6,t))
        for h in hops[k]: q=bounce(t,h,.25,.32); zz+=q[0];sq*=q[1]
        S.add(k,X((p[0],p[1],zz),(.92/np.sqrt(sq),.92/np.sqrt(sq),.92*sq),rz=.15))
    for i,k in enumerate(FR3):
        p=(-1.6+1.6*i+(.3),3.1); q=bounce(t,d["d6"]+.2+.15*i,.25); person(S,k,p,q[0],q[1],.12*np.sin(t*1.2+i*2)+face(p,(0,-4))*1.0,1.3)
    lights_bg(S,3); S.light((-3,-4.5,8),(0,.4,0),2.6,2.6,(40,30,20),1.5); S.light((7,5,5),(0,0,0),3,2,(9,11,16))
    k=ss(d["d1"],d["d2"]+1,t); S.look(mix((0,-7.2,3.2),(-.1,-9.0,6.0),k)+np.array([.15*(t-d["d3"])*.25,0,0]),mix((0,.6,.4),(-.1,.55,.1),k),36,.04)
    def draw(cv):
        o=ss(d["d2"]+.3,d["d2"]+.9,t)*(1-ss(d["e1"]-.8,d["e1"]-.45,t))
        for C in (arc((-2.6,1.15),(-1.15,-.75),0),arc((-2.6,-1.15),(-1.25,-1.15),0),arc((.95,1.15),(2.3,.3),0),arc((.95,-1.15),(2.3,-.3),0)): ground(cv,S,C,.055,1,(235,214,180),o*.75,True,glow=False)
        for p,s in(((-3.7,-2.35,0),"first vote"),((-.1,-2.35,0),"second vote"),((3.5,-1.25,0),"dinner")): q=pr(S,p); text(cv,s,q[0],q[1]+20,36,WHITE,o,FI)
        for t0,e,a,b_,c in ev:
            u=min([x[0] for x in ev if x[0]>t0]+[d["d6"]+3.0])-.5
            text(cv,"2 – 1",*pr(S,(-3.7,-.05,.05)),44,GOLD,win(t,t0+e-.45,t0+e+.25,.15),FR); text(cv,"2 – 1",*pr(S,(-.1,-.05,.05)),44,GOLD,win(t,t0+e+.6,t0+e+1.3,.15),FR)
            q=pr(S,(3.5,1.2,0)); text(cv,NAME[c],q[0],q[1]-46,72,UI[c],win(t,t0+e+1.55,u,.2),FR)
        text(cv,"The dish that waits always wins",W/2,1020,40,GOLD,win(t,d["d6"]+2.3,d["e1"]-.45),FI)
    return S,draw
# ================================================================ 5. fifty-five ballots, five rules
BAL=[("pizza taco noodles sushi burger",18),("burger noodles taco sushi pizza",12),("sushi burger noodles taco pizza",10),("taco sushi noodles burger pizza",9),("noodles burger taco sushi pizza",4),("noodles sushi taco burger pizza",2)]
BAL=[(a.split(),n) for a,n in BAL]; VOT=[r for r,n in BAL for _ in range(n)]; ORD=("pizza","burger","sushi","taco","noodles"); PX=dict(zip(ORD,(-6.2,-3.1,0,3.1,6.2)))
def groups(alive): return [next(c for c in r if c in alive) for r in VOT]
def pts(): return {c:sum(5-r.index(c) for r in VOT) for c in ORD}
def cols(g,px,wide=3,sp_=.66):
    out=[];n={}
    for c in g: i=n.get(c,0); n[c]=i+1; wd=wide if g.count(c)<=21 else 6; out.append((px[c]+(i%wd-(wd-1)/2)*sp_,1.15-(i//wd)*sp_))
    return out
_r=np.random.default_rng(11); _p=_r.permutation(55); CROWD=[(-4.95+.99*(j%11)+.16*_r.normal(),.9-.86*(j//11)+.10*_r.normal()) for j in np.argsort(_p)]
@lru_cache(None)
def plan():
    e=T; K=[]   # (time, positions, alive, px, label-kind)
    al=list(ORD); K.append((e["e1"]-2,CROWD)); K.append((e["e3"]-.15,cols(groups(al),PX)))
    two={"pizza":-2.6,"burger":2.6}; K.append((e["e4"]+.15,cols(groups(["pizza","burger"]),two)))
    K.append((e["e5"]-.95,cols(groups(al),PX))); seq=[]; tt=e["e5"]+.9
    for out in("noodles","taco","burger","pizza"): al.remove(out); seq.append((tt,out,list(al))); K.append((tt+.1,cols(groups(al),PX))); tt+=.88
    K.append((e["e6"]-.4,CROWD)); 
    duel=[]; tt=e["e7"]+.35
    for o in("pizza","burger","sushi","taco"): duel.append((tt,o)); K.append((tt,cols(groups([o,"noodles"]),{"noodles":-2.6,o:2.6}))); tt+=1.02
    K.append((e["e8"]-.35,CROWD)); return K,seq,duel,tt
def ped_state(t):
    """x, height and strength of every dish's pedestal"""
    e=T; K,seq,duel,dend=plan(); S={c:[PX[c],.55,1.] for c in ORD}; base=.55; P=pts(); a=ss(e["e4"]-.1,e["e4"]+.5,t)*(1-ss(e["e5"]-1.0,e["e5"]-.5,t))
    for c in ORD:
        x,h=PX[c],base*ss(e["e2"]-1.2,e["e2"]-.4,t)
        if c=="pizza": h+=.75*win(t,e["e3"]+1.1,e["e4"]-.1,.35); x=x+(-2.6-x)*a
        elif c=="burger": x=x+(2.6-x)*a; h+=.75*win(t,e["e4"]+1.5,e["e5"]-.95,.35)
        else: h-=1.9*a
        for tt,o,_ in seq:
            if c==o: h-=1.9*ss(tt-.1,tt+.3,t)*(1-ss(e["e6"]-.5,e["e6"]+.0,t))
        if c=="sushi": h+=.75*win(t,seq[-1][0]+.3,e["e6"]-.4,.35)
        k=ss(e["e6"]+.35,e["e6"]+1.7,t)*(1-ss(e["e7"]-.5,e["e7"]+.1,t)); h=h+(P[c]/191*2.5-h)*k
        k7=ss(e["e7"]-.4,e["e7"]+.2,t)*(1-ss(e["e8"]-.4,e["e8"]+.2,t))
        if k7>0:
            if c=="noodles": x=x+(-2.6-x)*k7; h+=.75*ss(dend,dend+.35,t)*k7
            else:
                up=0
                for i,(tt,o) in enumerate(duel):
                    if o==c: up=ss(tt-.25,tt+.1,t)*(1-ss(tt+.78,tt+1.02,t)) 
                x=2.6 if k7>=.999 else x+(2.6-x)*k7*0; h=h*(1-k7)+k7*(-1.9+up*2.45)
        S[c]=(x,h)
    return S
def s_rules(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); e=T; K,seq,duel,dend=plan(); ps=ped_state(t)
    for c,(x,h) in ps.items():
        if h>-1.6 and (h>.02 or t>e["e3"]): S.add("ped",X((x,3.1,h),(1.12,1.12,2.6)));
        if h>-1.5: S.add(c,X((x,3.1,max(h,0) if t<e["e3"] else h),1.12,rz=.15))
    x0=[];ti=[]
    for i in range(55):
        dl=.010*((i*17)%23); keys=[(a+(dl if j else 0),p[i]) for j,(a,p) in enumerate(K)]
        a=e["e1"]+.5+.030*((i*29)%55); s0=CROWD[i]; p,z,sq=hop(t,keys,.30,1.6,.17)
        if i in(0,20,35) and False: pass
        dr=(1-ss(a,a+.42,t))*7; land=t-a-.42; 
        if land>0 and land<.5 and z==0: sq*=1-.16*np.exp(-land*9)*np.cos(land*26)
        if dr>=6.99: x0.append(X((0,0,-50))); ti.append((0,0,0)); continue   # every figure keeps its own slot, or motion blur joins different figures
        r=.16*np.sin(t*.9+i*1.7)-p[0]*.05; s=.80; x0.append(X((p[0],p[1],z+dr),(s/np.sqrt(sq),s/np.sqrt(sq),s*sq),rz=r)); ti.append(DC[VOT[i][0]])
    S.many("doll",np.array(x0+[X((0,0,-50))]*(56-len(x0))),np.array(ti+[(0,0,0)]*(56-len(ti))))
    S.light((-6,-6,11),(0,.8,0),4,4,(46,35,24),1.5); S.light((9,8,6),(0,0,0),4,3,(9,11,16))
    k=ss(e["e1"]-.4,e["e2"]+.6,t); hi=ss(e["e6"],e["e6"]+1.2,t)*(1-ss(e["e7"]-.4,e["e7"]+.4,t)); z=ss(e["e4"]-.1,e["e4"]+.8,t)*(1-ss(e["e5"]-.95,e["e5"]-.2,t))+ss(e["e7"]-.3,e["e7"]+.5,t)*(1-ss(e["e8"]-.5,e["e8"]+.3,t))
    P=mix((1.8,-8.5,3.0),(0,-13.6,7.7),k); Q=mix((0,0,.5),(0,1.5,.75),k); P=mix(P,(0,-14.2,6.4),hi); P=mix(P,(0,-11.4,7.0),z*.8); q8=ss(e["e8"],e["f1"],t); P=mix(P,(0,-12.2,5.6),q8); Q=mix(Q,(0,1.3,.8),q8); S.look(P,Q,36,.05)
    def draw(cv):
        def head(s,sub,o): text(cv,s,W/2,96,58,WHITE,o,FR); text(cv,sub,W/2,146,32,(214,204,190),o)
        def lab(c,s,cc,o,sz=54,dz=0,up=None): x,h=ps[c]; up=up or dict(pizza=.75,burger=1.42,sushi=.85,taco=1.0,noodles=1.2)[c]; q=pr(S,(x,3.1,h+up)); text(cv,s,q[0],q[1]-16+dz,sz,cc,o,FR)
        cnt=lambda al:{c:groups(al).count(c) for c in al}
        # ballots
        o=win(t,e["e2"]+1.7,e["e3"]-.25,.4)
        if o>0:
            cv.drawRect(skia.Rect.MakeWH(W,H),skia.Paint(Color=col((10,7,5),o*.62))); text(cv,"The 55 ballots",W/2,170,56,WHITE,o,FR)
            for j,(r,n) in enumerate(BAL):
                x=W/2+(j-2.5)*262; a=o*ss(e["e2"]+1.9+.16*j,e["e2"]+2.3+.16*j,t); text(cv,f"{n} people",x,270,38,GOLD,a,FR)
                for m,d_ in enumerate(r): pill(cv,x,335+m*92,226,72,np.array(UI[d_])*.30,a*.95); text(cv,f"{m+1}",x-88,346+m*92,26,GREY,a,IB,shadow=False); text(cv,NAME[d_],x+10,348+m*92,36,UI[d_],a,FR,shadow=False)
        o=win(t,e["e3"]+.1,e["e4"]-.05); head("Rule 1: most first choices","each person stands behind their favorite",o)
        for c,n in cnt(ORD).items(): lab(c,str(n),GOLD if c=="pizza" else WHITE,o*ss(e["e3"]+.7,e["e3"]+1.1,t),66 if c=="pizza" else 50)
        o=win(t,e["e4"]+.1,e["e5"]-.95); head("Rule 2: top two in a runoff","everyone moves to whichever of the two they like better",o)
        for c,n in cnt(["pizza","burger"]).items(): lab(c,str(n),GOLD if c=="burger" else WHITE,o*ss(e["e4"]+1.2,e["e4"]+1.6,t),66 if c=="burger" else 50)
        o=win(t,e["e5"]-.4,e["e6"]-.3); head("Rule 3: knock out last place, repeat","voters whose dish is gone move to their next choice",o); cur=list(ORD);t0=e["e5"]-.3
        for tt,out,al in seq+[(e["e6"]-.35,None,None)]:
            oo=win(t,t0+.25,tt+.05,.14)*o
            for c,n in cnt(cur).items():
                last=n==min(cnt(cur).values()) and len(cur)>1; lab(c,str(n),(255,120,96) if last else GOLD if len(cur)==1 else WHITE,oo if len(cur)>1 else 0,52)
            if len(cur)==1: lab("sushi","last one left",GOLD,win(t,t0+.3,tt)*o,46)
            cur=al; t0=tt
        P_=pts(); k=ss(e["e6"]+.35,e["e6"]+1.7,t); o=win(t,e["e6"]+.0,e["e7"]-.15); head("Rule 4: points for every place","5 for first, 4 for second, 3, 2, 1. Height = total points",o)
        for c in ORD: lab(c,str(round(P_[c]*k)),GOLD if c=="taco" and k>=1 else WHITE,o*ss(e["e6"]+.3,e["e6"]+.6,t),66 if c=="taco" and k>=1 else 50)
        o=win(t,e["e7"]+.0,e["e8"]-.1); head("Rule 5: beat every other dish, one on one","",o)
        for i,(tt,c) in enumerate(duel):
            g=cnt([c,"noodles"]); oo=win(t,tt+.22,tt+1.0,.12)*o
            if i==3: oo=ss(tt+.22,tt+.34,t)*o
            lab("noodles",str(g["noodles"]),GOLD,oo,66); 
            if i<3 or t<dend: lab(c,str(g[c]),WHITE,oo*(1 if i<3 else 1-ss(dend-.1,dend,t)),50)
        for c,s in zip(ORD,("most first choices","runoff","knock-out","points","one on one")): 
            o=ss(e["e8"]+.3+.42*ORD.index(c),e["e8"]+.6+.42*ORD.index(c),t)*(1-ss(e["f1"]-.75,e["f1"]-.45,t)); lab(c,NAME[c],UI[c],o,46,-40); lab(c,"wins by "+s if False else s,WHITE,o,30,0)
        text(cv,"The same 55 ballots every time",W/2,1020,40,WHITE,win(t,e["e8"]+2.2,e["f1"]-.45),FI)
    return S,draw
# ================================================================ 6. Arrow's four demands
def tile_tex(lines,num):
    s=skia.Surface(900,588); cv=s.getCanvas(); cv.clear(skia.Color(222,170,110)); r=np.random.default_rng(num)
    for i in range(260): y=r.uniform(0,588); p=skia.Path(); p.moveTo(-10,y); p.cubicTo(300,y+r.uniform(-14,14),600,y+r.uniform(-14,14),910,y+r.uniform(-6,6)); cv.drawPath(p,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=float(r.uniform(.6,2.4)),Color=skia.Color(140,82,36,int(r.uniform(14,52)))))
    n=len(lines)
    for i,l in enumerate(lines): f=skia.Font(FR,140); w=f.measureText(l); f.setSize(140*min(1,800/w)); w=f.measureText(l); cv.drawString(l,450-w/2,340+(i-(n-1)/2)*158,f,skia.Paint(AntiAlias=True,Color=skia.Color(40,14,4)))
    a=s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]/255.; return a**2.2
TILES=[(("No loops",),"loops"),(("If all agree,","so be it"),"agree"),(("Only those","two count"),"two"),(("No dictator",),"dict")]
@lru_cache(None)
def tiles(): return [tex(k,tile_tex(l,i)) for i,(l,k) in enumerate(TILES)]
SL=(-2.33,-.777,.777,2.33)
def tile_events():
    f=T; F=f["f7"]; ev=[(f["f2"]+.35,0,1),(f["f3"]+.35,1,1),(f["f4"]+.35,2,1),(f["f6"]+1.9,3,1),(f["f6"]+2.55,0,0)]
    ev+=[(F+1.5,0,1),(F+1.5+.62,2,0),(F+3.3,2,1),(F+3.3+.62,3,0),(F+5.1,3,1),(F+5.1+.62,1,0)]; return ev
def s_arrow(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); f=T; tx=tiles(); S.add("tray",X((0,.4,0))); st=[0,0,0,0]
    rest=[np.array([SL[i]*1.12,-1.75,.17]) for i in range(4)]; slot=[np.array([SL[i],.4,.225]) for i in range(4)]; ev=tile_events(); jolt=0
    for i in range(4):
        p=rest[i].copy(); rx=0; ry=0
        for a,j,on in ev:
            if j!=i or t<a: continue
            if on: u=cl((t-a)/.62); e=u*u*(3-2*u); p=mix(rest[i],slot[i],e); p[2]+=1.15*4*u*(1-u)*(1-.35*u); rx=.25*np.sin(np.pi*u)
            else: u=cl((t-a)/.60); p=mix(slot[i],rest[i],u); p[2]+=1.5*4*u*(1-u); rx=-2*np.pi*u*0+.9*np.sin(np.pi*u); ry=.25*np.sin(np.pi*u)*(1 if i%2 else -1)
        if t<f["f2"]: p=p+0
        S.add("tile",X(p,1,rx=rx,ry=ry),tex=tx[i])
    # the would-be dictator and three subjects
    a=f["f5"]; q=(3.9,2.6); z=bounce(t,a-.1,.2); person(S,"king",(0,2.75),z[0],z[1],.1*np.sin(t),1.55,(.45,.05,.06))
    for i,k in enumerate(FR3): x=(-3.1,-1.7,1.7)[i]; b_=bounce(t,f["f3"]+1.5+.08*i,.25); person(S,k,(x,2.7),b_[0],b_[1],face((x,2.7),(0,-3))+.1*np.sin(t*1.1+i),1.25)
    lights_bg(S,5); S.light((-4.5,-4,7.5),(0,.2,0),2.4,2.4,(40,30,20),2); S.light((6,6,5),(0,0,0),3,2,(9,11,16))
    k=ss(f["f1"]-.4,f["f2"]+.4,t); P=mix((-3.6,-5.4,2.6),(0,-6.5,7.0),k); Q=mix((-.8,.5,.5),(0,.42,.1),k); k2=ss(f["f8"]-.3,f["g1"],t); P=mix(P,(.15,-5.9,6.4),k2); S.look(P,Q,36,.05)
    def draw(cv):
        o=win(t,f["f1"]+3.7,f["f2"]-.35); text(cv,"Kenneth Arrow",120,120,72,WHITE,o,FR,"l"); text(cv,"proof published 1950–51, Nobel Prize 1972",122,176,36,GOLD,o,None,"l")
        def cap(a,b,s1,s2): o=win(t,a,b); text(cv,s1,W/2,985,48,WHITE,o,FR); text(cv,s2,W/2,1035,32,(220,210,196),o)
        cap(f["f2"]+.2,f["f3"]-.05,"No loops","the group’s list must run from best to worst"); cap(f["f3"]+.2,f["f4"]-.05,"If everyone agrees, the group agrees",""); cap(f["f4"]+.2,f["f5"]-.05,"Only those two count","pizza against sushi must not hinge on tacos"); cap(f["f5"]+.0,f["f6"]-.1,"No dictator","no one person always decides")
        F=f["f7"]; cap(f["f6"]+2.8,F+1.5,"Head-to-head majority votes","keep the other three, but can loop"); cap(F+2.2,F+3.35,"Points for every place","keep the other three, but a third dish can flip the result"); cap(F+4.0,F+5.15,"One person’s list decides","keeps the other three, but that’s a dictator"); cap(F+5.8,f["f8"]+.1,"The same fixed answer every time","keeps the other three, but ignores everybody")
        o=win(t,f["f8"]+.5,f["g1"]-.4); text(cv,"Arrow’s impossibility theorem",W/2,985,54,GOLD,o,FR); text(cv,"covers ranked ballots, three or more choices. Score ballots sit outside this proof, with troubles of their own",W/2,1035,30,(226,216,202),o)
    return S,draw
# ================================================================ 7. real elections
def s_boxes(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); g=T; x=[];c=[]; HOT=(6*21+11,5*21+14); k=ss(g["g2"]+3.85,g["g2"]+4.5,t); r=np.random.default_rng(3); HP=[((i%21-10)*1.05,(i//21-5)*1.05) for i in HOT]; hp=np.mean(HP,0)   # the two boxes with a loop; 420 boxes stand for "more than 400"
    for i in range(420):
        a,b=i%21,i//21; p=((a-10)*1.05,(b-5)*1.05); z=0
        if i in HOT: z=.55*k
        cc=np.array((.34,.26,.18))*r.uniform(.75,1.25)
        if i in HOT: cc=mix(cc,(.9,.42,.06),k)
        x.append(X((*p,z),1.18,rz=r.normal()*.05)); c.append(cc)
    S.many("ballotbox",np.array(x),np.array(c)); 
    for q in HP:
        if k>.05: S.add("ring",X((*q,.01),(.75*k,.75*k,1)),(1.7,1.1,.35),1)
    S.light((-6,-7,11),(0,0,0),4,4,tuple(np.array((40,30,20))*(1-.72*k)),1); S.light((9,9,6),(0,0,0),4,3,(8,10,15)); [S.light((q[0]-.8,q[1]-1.5,7),(*q,.4),.7,.7,tuple(np.array((330,240,140))*k),30) for q in HP]; lights_bg(S,6,y=34)
    a=ss(g["g1"]-.4,g["g2"]+3.6,t); P=mix((-3.5,-9.8,1.7),(.5,-15.5,10.8),a); Q=mix((-1.5,-3.5,.5),(0,-.2,0),a); kk=ss(g["g2"]+3.6,g["g3"]-.6,t); P=mix(P,(hp[0]+.6,hp[1]-6.2,3.9),kk); Q=mix(Q,(*hp,.5),kk); S.look(P,Q,36,.05,np.linalg.norm(np.array(P)-(*hp,.4)) if kk>0 else None)
    def draw(cv):
        o=win(t,g["g2"]+1.6,g["g3"]-.35); strip(cv,o,dk=.9); text(cv,"More than 400 American elections with ranked ballots, 2004–2024",W/2,960,44,WHITE,o,FR); text(cv,"2 with a loop at the top",W/2,1018,42,GOLD,o*ss(g["g2"]+3.95,g["g2"]+4.35,t),FR)
        for q,n_ in zip(HP,("Minneapolis 2021","Oakland 2022")): u=pr(S,(*q,1.75)); tag(cv,n_,u[0],u[1],34,WHITE,o*ss(g["g2"]+4.5,g["g2"]+4.9,t),FR)
    return S,draw
CAND=dict(A=((-3.0,2.0),(.72,.44,.12)),G=((3.0,2.0),(.10,.36,.38)),W_=((0,-2.5),(.44,.15,.36)))
@lru_cache(None)
def city():
    n=dict(A=3236,W_=2879,G=2800,o=612); N=9527; s=.62; P=[]
    for j in range(-75,76):
        for i in range(-75,76):
            x=(i+.5*(j%2))*s; y=j*s*.866; 
            if x*x+(y*1.0)**2>6.0**2: P.append((x,y))
    P=np.array(P); P=P[np.argsort(np.hypot(P[:,0],P[:,1]))[:N]]; a=np.arctan2(P[:,1],P[:,0]); r=np.random.default_rng(8)
    lab=np.array(["o"]*N,dtype=object); un=r.permutation(N)[:n["o"]]; m=np.ones(N,bool); m[un]=False; idx=np.where(m)[0]; idx=idx[np.argsort((a[idx]-np.radians(90))%(2*np.pi))]; k=0
    for c in("A","W_","G"): lab[idx[k:k+n[c]]]=c; k+=n[c]
    cc={c:np.array(CAND[c][1]) for c in CAND}; cc["o"]=np.array((.80,.62,.42)); col_=np.array([cc[l] for l in lab])*r.uniform(.8,1.2,(N,1)); x=np.array([X((p[0]+r.normal()*.05,p[1]+r.normal()*.05,0),.78*r.uniform(.94,1.06),rz=face(p,(0,0))+r.normal()*.2) for p in P]); return x,col_
def s_city(t):
    S=Scene(); S.sky=(.09,.09,.13,.02,.018,.024,.02,.015,.01); S.add("floor",X()); g=T; x,c=city(); S.many("doll",x,c)
    ARW=[("A","G",g["g4"]+.3,"4,324 to 4,099"),("G","W_",g["g4"]+2.0,"3,708 to 3,635"),("W_","A",g["g4"]+3.6,"4,055 to 4,042")]
    for k,(p,cc) in CAND.items():
        z=0;sq=1
        for a,b,t0,_ in ARW:
            if a==k: q=bounce(t,t0,.5,.42); z+=q[0];sq*=q[1]
        if k=="W_": q=bounce(t,g["g5"]+.7,.5,.42); z+=q[0];sq*=q[1]
        person(S,"doll",(*p,0),z,sq,face(p,(p[0]*1.3,-9)),2.3,cc)
    k5=ss(g["g5"]+.5,g["g5"]+1.0,t)
    if k5>.05: S.add("ring",X((*CAND["W_"][0],.02),(.95*k5,.95*k5,1)),(1.7,1.15,.4),1)
    S.light((-14,-18,30),(0,0,0),10,10,(48,37,26),.5); S.light((20,20,12),(0,0,0),10,6,(12,15,22)); S.light((-1.5,-3,14),(0,.2,.5),2,2,(120,92,62),16)
    a=ss(g["g3"]-.35,g["g4"]+.2,t); P=mix((3,-43,30),(0,-13.4,9.6),a); Q=mix((0,-2,0),(0,-.35,.5),a); P=P+np.array([.10*(t-g["g4"]),0,0]); S.look(P,Q,38,.05)
    def draw(cv):
        o=win(t,g["g3"]+.3,g["g4"]-.1); strip(cv,max(o,win(t,g["g4"]+4.3,g["g5"]+.3),win(t,g["g5"]+.4,g["h1"]-.4)),dk=.92); text(cv,"Minneapolis, Ward 2, November 2021",W/2,930,56,WHITE,o,FR); text(cv,"9,527 ballots counted. Coat color = favorite among the top three; bare wood = ranked none of them",W/2,985,34,(228,218,204),o)
        nm=dict(A="Yusra Arab",G="Cam Gordon",W_="Robin Wonsley Worlobah"); o=ss(g["g4"]-.1,g["g4"]+.3,t)*(1-ss(g["h1"]-.7,g["h1"]-.4,t)); up=dict(A=2.75,G=2.75,W_=2.75)
        for k,(p,cc) in CAND.items(): q=pr(S,(*p,2.75)) if k!="W_" else pr(S,(p[0],p[1]-1.05,0)); tag(cv,nm[k],q[0],q[1]+(26 if k=="W_" else -14),36,GOLD if k=="W_" and k5>.5 else WHITE,o,FR)
        for a,b,t0,s in ARW:
            p,q=np.array(CAND[a][0]),np.array(CAND[b][0]); u=(q-p)/np.linalg.norm(q-p); ground(cv,S,arc(p+u*.85,q-u*.85,.0),.16,ss(t0,t0+.6,t),a=1-ss(g["h1"]-.7,g["h1"]-.4,t)); m=(p+q)/2; off=dict(A=(0,.95),G=(1.55,-.5),W_=(-1.55,-.5))[a]; r=pr(S,(m[0]+off[0],m[1]+off[1],.0)); tag(cv,s,r[0],r[1]+10,38,GOLD,ss(t0+.4,t0+.8,t)*(1-ss(g["h1"]-.7,g["h1"]-.4,t)),IB)
        text(cv,"The city’s rule, instant runoff (knock out last place), elected Worlobah",W/2,1030,36,WHITE,win(t,g["g5"]+.4,g["h1"]-.4))
        text(cv,"4,055 to 4,042 is the final result, after a recount",W/2,1030,36,WHITE,win(t,g["g4"]+4.3,g["g5"]+.3))
    return S,draw
# ================================================================ 8. back at the table
def s_end(t):
    S=Scene(); S.sky=WARM; S.add("floor",X()); h=T; t2=h["h1"]+4.55
    if t<h["h2"]-.3:
        if t<t2:
            for k,p,w in(("pizza",LEFT,h["h1"]+3.3),("sushi",RIGHT,1e9)): q=bounce(t,w,.28); S.add(k,X((*p,q[0]),(1/np.sqrt(q[1]),1/np.sqrt(q[1]),q[1]),rz=.2))
            for i,(k,a,b,d) in enumerate((("ana",(-1.0,1.3),(-2.05,1.3),2.2),("ben",(0,1.3),(1.5,1.3),2.4),("cleo",(1.0,1.3),(-1.0,1.3),2.3))): p,z,sq=hop(t,[(0,a),(h["h1"]+d,b)]); person(S,k,p,z,sq,face(p,(p[0]*.4,-4))+.15*np.sin(t+i))
            P,Q=mix((-.9,-7.4,2.8),(-.3,-7.2,2.8),ss(h["h1"],t2,t)),(0,.5,.5)
        else:
            for c in ORD: q=bounce(t,t2+1.9,.45,.42) if c=="noodles" else (0,1); x=dict(pizza=(-3.5,.2),burger=(-1.9,1.9),sushi=(1.9,1.9),taco=(3.5,.2),noodles=(0,-.6))[c]; S.add(c,X((*x,q[0]),(1.05/np.sqrt(q[1]),1.05/np.sqrt(q[1]),1.05*q[1]),rz=.2))
            P,Q=mix((.8,-8.0,4.4),(.3,-7.6,4.2),ss(t2,h["h2"],t)),(0,.55,.2)
        fo=None
    else:
        tri=dict(pizza=(-1.3,-.6),sushi=(1.3,-.6),taco=(0,1.45)); fin=dict(pizza=(-2.05,-.45),sushi=(0,-.65),taco=(2.05,-.45)); a=h["h5"]-.3
        for k in tri: p=track(t,[(0,tri[k]),(a,fin[k])],.8); q=bounce(t,h["h5"]+1.35,.0); S.add(k,X((*p,q[0]),.95,rz=.2))
        w=.55; t0=h["h3"]+.2; n=max(0,(min(t,a-.2)-t0)/.42)
        for i,k in enumerate(FR3):
            c=np.array([0,.2]); m=int(n); f=n-m; th=lambda j:np.radians(212-120*i+24*j); r_=3.2; pa=lambda j:c+r_*np.array([np.cos(th(j)),np.sin(th(j))*.86]); e=f*f*(3-2*f); base=mix(pa(m),pa(m+1),e) if n>0 else pa(0); z=.32*4*f*(1-f) if n>0 else 0
            seat=dict(ana=(-1.5,1.25),ben=(0,1.35),cleo=(1.5,1.25))[k]; b=t>a-.2; sq=1; rz=face(base,(base[0]*.3,-5)) if n<=0 else face(pa(m),pa(m+1))
            if b: base,z,sq=hop(t,[(0,pa(m)),(a-.15+.06*i,seat)],1.0,9,.62); j=bounce(t,h["h5"]+1.45+.1*i,.4,.4,2); z+=j[0]; sq*=j[1]; rz=face(seat,(seat[0]*.3,-5))
            person(S,k,base,z,sq,rz+.08*np.sin(t+i))
        u=ss(h["h3"]-.6,h["h3"]+2.2,t); v=ss(h["h4"]+.6,h["h5"]+.8,t); P=mix((-1.0,-7.6,2.2),(0,-8.2,7.8),u); Q=mix((0,.6,.5),(0,.35,.1),u); P=mix(P,(0,-7.0,2.7),v); Q=mix(Q,(0,.45,.6),v); w=ss(h["h5"]+2.2,END,t); P=mix(P,(0,-7.9,3.3),w); fo=None
    lights_bg(S,1); table_lights(S); S.look(P,Q,34,.05,fo)
    def draw(cv):
        o=win(t,h["h1"]+2.0,t2-.05); text(cv,"Two choices: a simple majority works",W/2,1010,46,WHITE,o,FR); o=win(t,t2+.5,h["h2"]-.35); text(cv,"More choices: usually one still beats all the rest",W/2,1010,46,WHITE,o,FR)
        text(cv,"Agree on the rule before you see the votes",W/2,1010,48,GOLD,win(t,h["h4"]+.1,h["h5"]-.3),FR)
        o=ss(h["h5"]+2.7,h["h5"]+3.3,t)*(1-ss(END-.7,END-.2,t)); text(cv,"Can a fair vote have no winner?",W/2,170,58,WHITE,o,FR); text(cv,"Yes. When what we want runs in a loop.",W/2,236,46,GOLD,o*ss(h["h5"]+3.2,h["h5"]+3.7,t),FI)
    return S,draw
CUT=[(0,s_dinner),(T["b1"]-.45,s_stairs),(T["c1"]-.4,s_lists),(T["d1"]-.4,s_order),(T["e1"]-.4,s_rules),(T["f1"]-.4,s_arrow),(T["g1"]-.4,s_boxes),(T["g3"]-.35,s_city),(T["h1"]-.4,s_end)]
def shot(t): return [f for a,f in CUT if t>=a-1e-6][-1]
def fade(t):
    k=ss(0,.7,t)*(1-ss(END-.9,END-.1,t))
    for a,_ in CUT[1:]: k*=1-.0*np.exp(-((t-a)/.05)**2)
    return k
