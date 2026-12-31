from lib import *
import phys
# ================= people (side view), drawn as shapes. unit: 1 = body height
def limb(c,P,w0,w1,p):
    P=[np.array(q,float) for q in P]; 
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]; wa=lerp(w0,w1,i/(len(P)-1)); wb=lerp(w0,w1,(i+1)/(len(P)-1)); d=b-a; n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-9)
        c.drawPath(path([a+n*wa,b+n*wb,b-n*wb,a-n*wa],True),p); c.drawCircle(*map(float,a),float(wa),p); c.drawCircle(*map(float,b),float(wb),p)
def person(c,pose,p,hair=0):
    """y up in body units, feet at y=0. pose: hand targets & leg spread"""
    lean=pose.get('lean',0.); H=np.array([.02+lean*.5,.50]); S=np.array([.0+lean,.80]); hd=np.array([.015+lean*1.18,.925])
    def ik(a,b,l1,l2,s):
        a,b=np.array(a,float),np.array(b,float); d=b-a; r=np.hypot(*d); r2=min(r,(l1+l2)*.995); b=a+d/r*r2; x=(l1*l1-l2*l2+r2*r2)/(2*r2); h=math.sqrt(max(0,l1*l1-x*x)); u=d/r; return [a,a+u*x+np.array([-u[1],u[0]])*h*s,b]
    for f,s in((pose['f1'],1),(pose['f2'],1)):
        L=ik(H,[f[0],f[1]+.035],.245,.245,s*pose.get('knee',1)); limb(c,L,.052,.027,p); a=L[-1]; limb(c,[a+[0,-.012],a+[.075*pose.get('face',1),-.022]],.022,.015,p)
    n=.075; c.drawPath(path([H+[-.066,-.02],H+[.066,-.02],[H[0]*.6+S[0]*.4+.052,.62],S+[.085,.0],S+[.05,.035],S+[-.05,.035],S+[-.085,.0],[H[0]*.6+S[0]*.4-.052,.62]],True),p); limb(c,[H,S],.056,.062,p)
    limb(c,[S,hd],.028,.026,p); c.drawOval(skia.Rect.MakeXYWH(float(hd[0]-.052),float(hd[1]-.066),.104,.135),p)
    if hair: c.drawOval(skia.Rect.MakeXYWH(float(hd[0]-.062-.012*pose.get('face',1)),float(hd[1]-.02),.12,.10),p); limb(c,[hd+[-.05*pose.get('face',1),.03],hd+[-.105*pose.get('face',1),-.03+pose.get('sway',0)*.4],hd+[-.12*pose.get('face',1),-.10+pose.get('sway',0)]],.026,.008,p)
    for h in(pose['h1'],pose['h2']): limb(c,ik(S+[0,-.01],h,.165,.175,pose.get('elb',-1)),.030,.018,p); 
# ================= beach
PB=30.; G,P=phys.G,phys.P; BX=lambda x:960+PB*np.asarray(x,float); BY=lambda y:540-PB*np.asarray(y,float)
_n1=noise_tex(2048,1.6,31); _n2=noise_tex(2048,2.6,32); _n3=noise_tex(1024,2.2,33)
def _sand():
    r=np.random.default_rng(3); Y=(540-np.arange(Hh))[:,None]/PB; X=(np.arange(W)-960)[None]/PB
    h=_n1[:Hh,:W]*.5+_n2[300:300+Hh,:W]*1.6+.55*np.sin(X*2.2+_n2[:Hh,:W]*2.2+Y*5.5)
    for _ in range(26):   # trails of footprints
        x,y,a=r.uniform(-32,32),r.uniform(1.5,18),r.uniform(-.5,.5)+(3.14 if r.random()<.5 else 0)
        for k in range(r.integers(14,60)):
            a+=r.normal(0,.05); x+=.75*math.cos(a); y+=.75*math.sin(a); s=.16*(1 if k%2 else -1); px,py=BX(x-s*math.sin(a)),BY(y+s*math.cos(a))
            if 4<px<W-5 and 4<py<Hh-5: q=h[int(py)-3:int(py)+4,int(px)-3:int(px)+4]; q-=3.2*np.exp(-(np.mgrid[-3:4,-3:4]**2).sum(0)/4.5)
    h=cv2.GaussianBlur(h.astype(f32),(0,0),1.0); sh=(np.roll(h,2,1)-np.roll(h,-2,1))*.75+(np.roll(h,2,0)-np.roll(h,-2,0))*.35   # low sun from the left/top
    c=np.array([.60,.385,.205],f32)*(1+.10*_n2[500:500+Hh,:W,None]); return (c*np.clip(1-.42*sh,.35,1.75)[...,None]).astype(f32)
SAND=_sand()
_bx=((np.arange(0,W,2)-960)/PB).astype(f32)[None]; _by=((540-np.arange(0,Hh,2))/PB).astype(f32)[:,None]
def samp(T,x,y): n=T.shape[0]; return cv2.remap(T,(x%n).astype(f32),(y%n).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def beach_bg(t):
    X=np.broadcast_to(_bx,(Hh//2,W//2)); Y=np.broadcast_to(_by,(Hh//2,W//2))
    wob=.42*np.sin(X*.33+1)+.26*np.sin(X*.81+t*.3)+.10*np.sin(X*2.1-t*.5); run=.75*np.sin(t*.85)+.35*np.sin(t*.85+X*.22)
    ys=wob+run; d=ys-Y
    dep=np.clip(-Y,0,40); w1=samp(_n3,X*9+t*14,Y*15-t*9); w2=samp(_n3,X*14-t*11+400,Y*20+t*13); ca=np.clip(1-np.abs(w1+w2)*1.0,0,1)**3
    k=np.exp(-dep*.17)[...,None]; col=np.array([.004,.055,.095],f32)*(1-k)+np.array([.055,.36,.36],f32)*k; col=col+np.array([.05,.11,.10],f32)*(ca*np.exp(-dep*.13))[...,None]
    s=(samp(_n3,(X+Y*.25)*7+t*10,Y*26+t*7)); col=col+np.clip(s-1.25,0,2)[...,None]*np.array([.34,.25,.16],f32)
    foam=0
    for j in range(3):
        u=((t*.085+j/3)%1); yc=-11*(1-u)**1.3+ys*.9; thick=.10+.34*u; q=(Y-yc-.35*np.sin(X*.41+j*2.1))/thick; am=np.sin(math.pi*u)**.7; foam=foam+am*np.where(q>0,np.exp(-q*q*6),np.exp(-np.abs(q)*.95)*np.clip(.55+.75*samp(_n3,X*24+j*200,Y*24-t*4),0,1))
    ed=np.exp(-np.clip(d,0,None)*2.6)*(d>0)*np.clip(.75+.6*samp(_n3,X*30,Y*30+t*5),0,1.2)+np.exp(-(d/.09)**2)*.7
    foam=np.clip(foam*.75+ed,0,1)[...,None]
    wm=cv2.resize(np.clip(d*9+.5,0,1).astype(f32),(W,Hh))[...,None]; wet=cv2.resize((ss(2.1,.6,Y-wob*1.0) if False else np.clip((1.9+wob-Y)/.9,0,1)).astype(f32),(W,Hh))[...,None]
    sea=cv2.resize((col*(1-foam)+np.array([.86,.80,.72],f32)*foam).astype(f32),(W,Hh)); fe=cv2.resize((np.exp(-(d/.09)**2)*.7).astype(f32),(W,Hh))[...,None]
    sd=SAND*(1-.50*wet)+wet*np.array([.03,.035,.04],f32); alp=cv2.resize(np.clip(.35+d*.6,0,1).astype(f32),(W,Hh))[...,None]
    o=sd*(1-wm)+(sd*(1-alp)*.6+sea*(1-(1-alp)*.6))*wm; return o*(1-fe*.6)+fe*.6*np.array([.85,.8,.72],f32)
SUN=np.array([.86,.51])   # shadow direction on screen (right, down)
def umbrella(c,x,y,r,c1,c2,ph):
    X,Y=float(BX(x)),float(BY(y)); R=r*PB; d=SUN*R*1.15
    c.drawOval(skia.Rect.MakeXYWH(X+d[0]-R,Y+d[1]-R*.92,2*R,2*R*.92),pt((.10,.05,.06),.55,blur=5))
    for i in range(12):
        a=ph+i*30; q=skia.Path(); q.moveTo(X,Y); q.arcTo(skia.Rect.MakeXYWH(X-R,Y-R,2*R,2*R),a,30.6,False); q.close(); m=(a+15)*math.pi/180; l=.80-.30*(math.cos(m)*SUN[0]+math.sin(m)*SUN[1]); k=c1 if i%2 else c2; c.drawPath(q,pt([v*l for v in k]))
    c.drawCircle(X,Y,3.2,pt((.95,.9,.8)))
def towel(c,x,y,a,cl):
    c.save(); c.translate(float(BX(x)),float(BY(y))); c.rotate(a); c.drawRect(skia.Rect.MakeXYWH(-13+3,-29+3,26,58),pt((.1,.05,.05),.4,blur=3)); c.drawRect(skia.Rect.MakeXYWH(-13,-29,26,58),pt(cl)); [c.drawRect(skia.Rect.MakeXYWH(-13,-29+k,26,5),pt((.95,.9,.82),.85)) for k in(6,18,40,50)]; c.restore()
def runner(c,x,y,dirn,ph,al=1.,sc=1.95,cl=(.86,.10,.06)):
    X,Y=float(BX(x)),float(BY(y)); H=1.75*PB*1.5*sc*.8; s=math.sin(ph)
    # long shadow: a running figure lying along the sun direction
    c.save(); c.concat(skia.Matrix.MakeAll(.34*-SUN[1]*H,SUN[0]*H,X,.34*SUN[0]*H*2.0,SUN[1]*H,Y,0,0,1)); q=pt((.10,.045,.05),.62*al)
    person(c,dict(f1=(.30*s,.03+.12*max(0,-math.cos(ph))),f2=(-.30*s,.03+.12*max(0,math.cos(ph))),h1=(-.22*s+.05,.66),h2=(.22*s+.05,.66),lean=.07,elb=-1),q); c.restore()
    c.save(); c.translate(X,Y); c.rotate(-math.degrees(dirn)); c.scale(sc,sc); sk=(.62,.36,.22)
    for q_ in(-1,1): limb(c,[[2*0,4.2*q_],[9.5*s*q_,4.6*q_]],2.6,2.2,pt(sk,al)); limb(c,[[0,8.2*q_],[-9*s*q_,9.5*q_]],2.2,1.8,pt(sk,al))
    c.drawOval(skia.Rect.MakeXYWH(-4.4,-9.5,8.8,19),pt(cl,al)); c.drawCircle(1.4,0,4.9,pt((.17,.09,.05),al)); c.restore()
def swimmer(c,x,y,dirn,ph,al=1.,cl=(.86,.10,.06)):
    X,Y=float(BX(x)),float(BY(y)); c.save(); c.translate(X,Y); c.rotate(-math.degrees(dirn)); c.scale(1.95,1.95); s=math.sin(ph)
    for k in range(4): c.drawOval(skia.Rect.MakeXYWH(-24-k*7+2*s,-5-k*1.2,12,10+k*2.4),pt((.95,.95,.92),.42*al*(1-k*.22),blur=2.5))
    for q_ in(-1,1): limb(c,[[0,6*q_],[11*math.cos(ph+(q_>0)*3.14),9*q_]],2.2,1.8,pt((.62,.36,.22),al)); c.drawCircle(11*math.cos(ph+(q_>0)*3.14),9*q_,3.4,pt((.95,.96,.95),.5*al,blur=2))
    c.drawOval(skia.Rect.MakeXYWH(-10,-6.5,16,13),pt(cl,al)); c.drawCircle(5,0,4.6,pt((.17,.09,.05),al)); c.restore()
def victim(c,t,x,y):
    X,Y=float(BX(x)),float(BY(y))
    for k in range(3): u=(t*.55+k/3)%1; c.drawCircle(X,Y,10+60*u,pt((.95,.96,.95),.5*(1-u),2.2))
    s=math.sin(t*7); 
    for q_ in(-1,1): limb(c,[[X,Y],[X+q_*(9+3*s*q_),Y-15-4*s*q_]],3.4,2.6,pt((.66,.42,.28))); c.drawCircle(X+q_*(9+3*s*q_),Y-15-4*s*q_,6+2*s,pt((.97,.97,.95),.5,blur=3))
    c.drawCircle(X,Y,7,pt((.08,.05,.04)))
def gpos(x,T_):
    L1=np.hypot(x-G[0],G[1]); 
    if T_*phys.VR<=L1: return G+(np.array([x,0])-G)*max(0,T_)*phys.VR/L1,0
    L2=np.hypot(P[0]-x,P[1]); u=min(1,(T_*phys.VS-L1*phys.VS/phys.VR)/L2); return np.array([x,0])+(P-np.array([x,0]))*u,1
def pline(img,P,cl,a,w):
    if a<=0.004 or len(P)<2: return
    o=Ov(); q=path(P); o.c.drawPath(q,pt((.05,.03,.05),.38*a,w*2.4,blur=4)); o.c.drawPath(q,pt(cl,a,w)); o.comp(img,1.,np.float32(1.9))
def beach(t):
    b1,b2,b3,b4=[t0(k) for k in('b1','b2','b3','b4')]; tx=[]; img=beach_bg(t); XL,XS=phys.XL,phys.XLs; o=Ov(); c=o.c
    for x,y,a,cl in((-7.5,15.2,20,(.10,.42,.50)),(9.8,14.7,-24,(.80,.33,.12)),(24.4,10.0,12,(.12,.30,.55)),(-27.5,7.6,-15,(.78,.52,.12))): towel(c,x,y,a,cl)
    for x,y,r,p,q,ph in((-9.6,16.2,1.9,(.93,.30,.16),(.97,.93,.86),4),(11.8,15.9,1.8,(.10,.50,.58),(.97,.93,.86),11),(26.6,11.5,1.9,(.95,.66,.16),(.97,.93,.86),20),(-29,9.6,1.7,(.16,.34,.62),(.97,.93,.86),8),(20,17,1.7,(.90,.36,.42),(.97,.93,.86),2)): umbrella(c,x,y,r,p,q,ph)
    # tower
    X,Y=float(BX(G[0]-2.6)),float(BY(G[1]+1.2)); c.drawRect(skia.Rect.MakeXYWH(X-34+60,Y-34+38,68,68),pt((.10,.05,.06),.5,blur=6)); c.drawRect(skia.Rect.MakeXYWH(X-34,Y-34,68,68),pt((.90,.86,.78))); [c.drawLine(X-34,Y-34+k,X+34,Y-34+k,pt((.62,.55,.48),.8,1.5)) for k in range(8,68,8)]; c.drawRect(skia.Rect.MakeXYWH(X-34,Y-6,68,12),pt((.84,.14,.08))); c.drawRect(skia.Rect.MakeXYWH(X-6,Y-34,12,68),pt((.84,.14,.08)))
    victim(c,t,*P); st=b3+.25; dur=6.0; TS=17.5/dur; s=(t-st)*TS
    o.comp(img,1.,np.array([1,.93,.84],f32))
    def rt(x): return np.stack([BX([G[0],x,P[0]]),BY([G[1],0,P[1]])],1)
    al=win(b2,b3+.0,t,.6)
    if al>0:
        L=rt(XS); D=cutpoly(dense(L,40),float(ss(b2,b2+1.3,t))); [pline(img,D[i:i+2],(1,1,1),al,4.5) for i in range(0,len(D)-1,2)]
        pline(img,cutpoly(dense(rt(XL)),float(ss(b2+3.9,b2+6.2,t))),(1,.62,.12),al,6)
        tx+=[('runs 5 meters a second',930,232,36,al*float(ss(b2+2.3,b2+2.8,t)),'Medium',(1,1,1),'mm'),('swims 2 meters a second',700,800,36,al*float(ss(b2+2.9,b2+3.4,t)),'Medium',(1,1,1),'mm')]
    if t>b3-.1:
        for x,cl in((XS,(1,1,1)),(15.,(.36,.62,1.)),(XL,(1,.62,.12))): pline(img,rt(x),cl,(.8 if x!=XL else 1.)*win(b3,b4,t,.5),3.5 if x!=XL else 5.)
    o=Ov(); c=o.c
    if t>b3-.1: [c.drawRoundRect(skia.Rect.MakeXYWH(float(BX(x))+(-58 if x==XS else (92 if x==15. else -76))-62,540-54-29,124,58),14,14,pt((.03,.03,.05),.72*win(b3,b4,t,.5))) for x in(XS,15.,XL)]
    if t<b3-.1:
        runner(c,*G,-.6,math.sin(t*2)*.35)
    else:
        for x,cl,k in((XS,(.95,.95,.98),0),(15.,(.28,.48,.95),1),(XL,(.98,.60,.10),2)):
            p,w=gpos(x,s); dr=math.atan2(-G[1],x-G[0]) if not w else math.atan2(P[1],P[0]-x)
            off=np.array([0,0.]) 
            if s>=phys.TL(x): off=np.array([(-1.7,1.7,0)[k],(.7,.9,-1.5)[k]]); 
            (swimmer if w else runner)(c,p[0]+off[0],p[1]+off[1],dr,t*13+k,1.,cl=cl)
    o.comp(img,1.,np.array([1,.93,.84],f32))
    if t>b3-.1:
        al=win(b3,b4,t,.5)
        for x,cl in((XS,(1,1,1)),(15.,(.36,.62,1.)),(XL,(1,.62,.12))):
            d=phys.TL(x); X=float(BX(x)); a=float(ss(d,d+.5,s))
            tx.append((f'{min(max(s,0),d):.1f} s',X+(-58 if x==XS else (92 if x==15. else -76)),540-54,44,al,'Medium',(1,.84,.45) if x==XL and s>d else (1,1,1),'mm'))
    return img*.60*np.array([1.04,.96,.92],f32),tx
# ================= ball
PS=165.; GY=945.; HX=lambda x:960+PS*(np.asarray(x,float)-3); HY=lambda y:GY-PS*(np.asarray(y,float)+1.5)
def _meadow():
    sk=sky_dusk(W,Hh,900,seed=8,k=1.15); r=np.random.default_rng(6); o=Ov(); c=o.c; x=np.arange(0,W+20,8.)
    for k,(b,a,cl) in enumerate(((845,34,(.25,.17,.24)),(880,26,(.15,.105,.16)),(912,14,(.075,.06,.09)))):
        y=b-a*(np.sin(x*.0021*(k+1)+k*2)+.5*np.sin(x*.0057+k)+.12*np.sin(x*.03+k)); c.drawPath(path(list(zip(x,y))+[(W+20,Hh+5),(-5,Hh+5)],True),pt(cl))
        if k==1:
            for _ in range(60): X=r.uniform(0,W); h=r.uniform(16,46); Y=float(np.interp(X,x,y))+3; [c.drawOval(skia.Rect.MakeXYWH(float(X+r.normal(0,h*.22)-h*.28),float(Y-h*q),float(h*.56),float(h*.5)),pt(cl)) for q in(.5,.75,.95,.65)]
    c.drawRect(skia.Rect.MakeXYWH(0,940,W,200),pt((.045,.045,.05)))
    o.comp(sk); return sk
MEAD=_meadow(); _r=np.random.default_rng(9); GR=[(_r.uniform(-10,W+10),_r.uniform(930,1085),_r.uniform(12,34),_r.normal(0,5),_r.random()) for _ in range(5200)]; GR.sort(key=lambda g:g[1])
def grass(img,t):
    o=Ov(); c=o.c
    A=[skia.Path() for _ in range(4)]
    for x,y,h,l,q in GR:
        s=l+4.5*math.sin(t*1.1+x*.006+q)*h/30; hh=h*(1+(y-930)/150); p=A[int(q*4)]; p.moveTo(x-1.6,y); p.quadTo(x+s*.3,y-hh*.6,x+s,y-hh); p.quadTo(x+s*.3+1.6,y-hh*.5,x+1.8,y); p.close()
    for p,cl in zip(A,((.06,.06,.065),(.085,.08,.07),(.12,.10,.075),(.20,.14,.08))): c.drawPath(p,pt(cl))
    o.comp(img)
def thrower(c,x,face,pose,p): c.save(); c.translate(float(x),GY); c.scale(1.72*PS*face,-1.72*PS); person(c,dict(pose,face=1),p,hair=pose.get('hair',0)); c.restore()
def folks(img,t,thr,cat):
    """thr: time since release (neg before); cat: time relative to catch"""
    hy=1.5/1.72; w=float(ss(-.55,-.2,thr)*(1-ss(-.2,.0,thr))); f=float(ss(-.16,.05,thr)); g=float(1-ss(.35,1.1,thr)); 
    hand=np.array([.30,.62])*(1-max(w,f*g)); hand=hand+np.array([-.10,.80])*w+np.array([.235,.875])*f*g*(1-w); rest=1-(w+f*g*(1-w)); 
    if rest>0: hand=np.array([.26,.60])*rest+(np.array([-.10,.80])*w+np.array([.235,.875])*f*g*(1-w))
    P1=dict(f1=(.13+.05*f*g,0),f2=(-.13,0),h1=hand,h2=(.20,.58),lean=.02+.05*f*g-.03*w,hair=1,sway=.02*math.sin(t*2),elb=-1,knee=1)
    c_=float(ss(-.9,-.15,cat)*(1-ss(.35,1.1,cat))); P2=dict(f1=(.12,0),f2=(-.12,0),h1=np.array([.20,.56])*(1-c_)+np.array([.235,.875])*c_,h2=np.array([.16,.53])*(1-c_)+np.array([.225,.85])*c_,lean=.02+.03*c_,elb=-1,knee=1)
    x1=float(HX(0))-.235*1.72*PS; x2=float(HX(6))+.235*1.72*PS; o=Ov(); c=o.c
    for dx,dy,cl in((1.8,-1.8,(1.,.60,.34)),(0,0,(.035,.03,.045))):
        for x,fc,ps,s in((x1,1,P1,1),(x2,-1,P2,-1)): c.save(); c.translate(dx*s,dy); thrower(c,x,fc,ps,pt(cl)); c.restore()
    o.comp(img)
def bpath(k,n=70): q=np.linspace(0,phys.TB,n); return np.stack([HX(q*phys.D/phys.TB),HY(phys.yb(q,k))],1)
def ballat(img,k,tau,a=1.,col=WH,trail=.22):
    q=np.linspace(max(0,tau-trail),tau,14); p=np.stack([HX(q*5.),HY(phys.yb(q,k))],1); poly(img,p,np.linspace(1,9,13),np.asarray(col)*.35*a*np.linspace(0,1,13)[:,None])
    X,Y=map(float,p[-1]); o=Ov(); o.c.drawCircle(X,Y,11,pt([min(1,v) for v in np.asarray(col)*.95])); o.comp(img,a); glow(img,X,Y,14,*(np.asarray(col)*.35*a),1.4)
KS=((0.,IC),(2.,IC),(1.,AM))
def ball(t):
    c1,c2,c3,c4,c5=[t0(k) for k in('c1','c2','c3','c4','c5')]; tx=[]; img=MEAD.copy(); TB=phys.TB
    dim=1-.45*float(ss(c2+1.4,c2+2.4,t)); img*=dim
    rel=[c1+1.35,c1+3.2+0]  # real-time throws
    r0=c1+1.35; folks(img,t,t-r0 if t<c2+1.2 else 9,t-r0-TB if t<c2+1.4 else (min(0,(t-c3-1.2-5.2)) if c3+.4<t<c3+7.2 else 0)); 
    if t<r0+TB+.5:
        if t>=r0: tau=min(t-r0,TB); ballat(img,1.,tau,1-float(ss(TB+.1,TB+.5,t-r0)))
    # alternatives
    ap={0.:c2+2.0,2.:c2+3.5,1.:c2+5.5}
    for k,cl in KS:
        a=float(ss(ap[k],ap[k]+.9,t))
        hl=1.
        if t>c3-.4: hl=(.35 if k!=1 else 1.)
        if t>c4-.2: 
            z={0.:win(c4,c4+3.1,t,.5),2.:win(c4+3.0,c4+5.2,t,.5),1.:float(ss(c4+5.0,c4+5.6,t))}[k]; hl=lerp(.35,1.15,z)
        if t>c5: hl*= (1-.6*float(ss(c5,c5+1,t))) if k!=1 else 1.15
        if a>0: glowline(img,cutpoly(bpath(k),a),cl,.85*hl,2.6 if k!=1 else 3.6)
        if a>0 and t<c3-.1:   # looping ghosts, same clock
            u=(t-ap[k])/.9*TB if t<ap[k]+.9 else ((t-c2)*.55%1.25)*TB
            if u<=TB: ballat(img,k,u,.9*(1-float(ss(c3-.6,c3-.1,t))),cl if k!=1 else WH)
    # score meter
    s0=c3+2.7; sl=c3+7.0; al=win(c3+1.4,c4+.0,t,.6)
    if al>0:
        u=float(np.clip((t-s0)/(sl-s0),0,1)); tau=u*TB; S,tt,cum=phys.act(1); ballat(img,1.,tau,al); vy=.5*phys.g*(TB-2*tau); KE=.5*phys.m*(25+vy*vy); PE=phys.m*phys.g*phys.yb(tau)
        x0=90; y0=150; o=Ov(); c=o.c; c.drawRoundRect(skia.Rect.MakeXYWH(x0-30,y0-50,360,330),18,18,pt((.02,.02,.05),.60)); sc=250/4.5
        for i,(v,cl) in enumerate(((KE,(1.,.66,.26)),(PE,(.45,.72,1.)))): c.drawRoundRect(skia.Rect.MakeXYWH(x0,y0+34+i*88,300,16),8,8,pt((1,1,1),.12)); c.drawRoundRect(skia.Rect.MakeXYWH(x0,y0+34+i*88,float(max(8,v*300/4.6)),16),8,8,pt(cl))
        o.comp(img,al); tx+=[('+  moving fast',x0,y0+8,32,al,'Regular',(1,.80,.50),'lm'),('\u2212  being up high',x0,y0+96,32,al,'Regular',(.66,.84,1),'lm'),('score',x0,y0+222,34,al,'Light',(1,1,1),'lm'),(f'{float(np.interp(tau,tt,cum)):.2f}',x0+300,y0+220,58,al,'Medium',(1,1,1),'rm')]
    # scores
    for k,ta,Y,cl in((0.,c4+.9,float(HY(0))+48,(.78,.88,1)),(2.,c4+4.0,float(HY(2*phys.HB))-44,(.78,.88,1)),(1.,c4+5.4,float(HY(phys.HB))-50,(1,.80,.42))):
        a=float(ss(ta,ta+.4,t)); 
        if a>0:
            if k!=1: a*=1-.7*float(ss(c5,c5+1,t))
            tx.append((f'{phys.act(k)[0]:.2f}',960,Y,56 if k!=1 else 66,a,'Medium',cl,'mm'))
        # run along during the sentence
        rr={0.:(c4+.1,c4+.1+1.2),2.:(c4+2.9,c4+4.1),1.:(c4+4.5,c4+5.7)}[k]
        if rr[0]<t<rr[1]+.1: ballat(img,k,min(TB,t-rr[0]),1.,WH)
    a=float(ss(c5+.9,c5+1.5,t)); 
    if a>0: tx.append(('the action',960,float(HY(phys.HB))+58,54,a,'Regular',(1,.86,.62),'mm'))
    if t>c4+.6: tx.append(('150 g ball, 6 m, 1.2 s. Action in joule-seconds.',960,1040,30,float(ss(c4+.6,c4+1.2,t))*.8,'Light',(.75,.78,.85),'mm'))
    if t>c5+1.2:
        q=(t-c5-1.4)%2.4
        if 0<q<1.2: ballat(img,1.,q,1.)
    grass(img,t); return img,tx
