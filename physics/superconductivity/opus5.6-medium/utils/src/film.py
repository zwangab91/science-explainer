import numpy as np,sys
from gl3 import *
import ptlib as PT,sets as S
from sets import AT,jig,FL,YB,BY,ballcam,orb
LOW=False;SPP=3
CB=np.array([.10,.55,.95]);CO=np.array([1.,.48,.10]);tR=(1.,.45,.36)
_L={}
def lazy(n,f):
    if n not in _L:_L[n]=f()
    return _L[n]
def sz(): return (640,360) if LOW else (1600,900)
def spp(): return 2 if LOW else SPP
def show(im,z=1.): put(im,z);fb.use();add()
def pj(c,P):
    x,y,z=PT.proj(c,P);return np.stack([x,y],-1),z
def seg(*n): return n
def hid_sphere(c,P,o,r):
    """is P behind (or inside) a sphere, seen from the camera"""
    e=c[:3];d=P-e;L=np.linalg.norm(d,axis=-1);d=d/L[...,None];oc=e-o;b=(d*oc).sum(-1);q=b*b-(oc@oc)+r*r;return (q>0)&(-b-np.sqrt(np.maximum(q,0))<L-1e-3)
def flow(c,o,R,y,I,t,n=7,sp=1.,ln=.55,hid=None,w=4.,col=CB,alt=0.):
    """glowing streaks running round a horizontal ring: the current"""
    if I<.004: return
    for k in range(n):
        a=2*np.pi*k/n+t*sp;u=np.linspace(0,1,26);th=a+ln*(u-1);P=np.stack([o[0]+R*np.cos(th),np.full_like(th,o[1]+y),o[2]-R*np.sin(th)],1);xy,z=pj(c,P);g=u**1.6*np.minimum(1,(1-u)*7)**.8*I
        if hid is not None: g=g*~hid(P)
        line(xy,col[None]*g[:,None]*1.5,w*c[12]*18/z);dots(xy[-5:-4],[w*3.*c[12]*18/z[-5]],[col*.75*g[-5]])
# -------------------------------------------------- the floating ball
def fl_ball(): return lazy('bl',lambda:[v for v in np.load('cache/ball.npz').values()])
def ballshot(t,f,az,el,d,I=1.,B=0.,tgt=(0,-.55,0),dim=1.,fov=26):
    c=ballcam(az,el,d,fov,tgt);show(S.s_ball(c,sz(),spp(),f,dim));o=np.array([0,BY,0]);hb=lambda P:hid_sphere(c,P,o,1.27)
    for y in(-.8,-2.5): flow(c,o,2.2,y,I*.85,t,7,1.5,.5,hb,2.6)
    if B>0:
        for ln in fl_ball():
            if len(ln)<80: continue
            ln=ln[::6]
            for ph in np.arange(10)*2*np.pi/10+.2:
                P=np.stack([ln[:,0]*np.cos(ph),BY+ln[:,1],ln[:,0]*np.sin(ph)],1);xy,z=pj(c,P);g=(.35+.65*(np.sin(np.arange(len(P))*.42-t*3.)>.2))*~hb(P)*np.clip((7.5-np.hypot(P[:,0],P[:,2]))/3,0,1)
                line(xy,np.array([.35,.45,.95])[None]*(g*B*.42)[:,None],1.3)
    return c
def s_open(t,f):
    az=kf(t,(0,.95),(12,.35),(23,.05),(31,-.1));el=kf(t,(0,-.30),(5,-.24),(12,.12),(18,.40),(31,.14));d=kf(t,(0,10.5),(10.5,13.5),(19,14.5),(31,12.8))
    ballshot(t,f,float(az),float(el),float(d),ss(q('a2')-.2,q('a2')+1.4,t),0.,(0,float(kf(t,(0,-.15),(6,-.3),(12,-.7),(22,-.8),(26,-1.15),(31,-1.15))),0))
    a=win(t,.8,q('a2')-.2);text('gravity sensor in Membach, Belgium: a hollow niobium ball, 2.5 cm across (cutaway, simplified)',960,1000,28,'i',tG,win(t,q('a1',2)-.1,q('a2')-.2),'m')
    text('10,000 days on 20 December 2022',960,945,38,'im',tW,win(t,q('a1',3)-.1,q('a2')-.2),'m')
    text('blue: the current',960,1000,30,'i',tCY,win(t,q('a2')+1.2,q('a2',1)+.1),'m')
    a=win(t,q('a3',0,1)+.3,q('b1')-.4,1.,.6);text('Superconductivity',960,905,128,'cb',(1,.95,.87),a,'m',2)
    return dict(expo=1.2,fade=ss(.1,1.5,t)*(1-ss(q('b1')-.55,q('b1')-.2,t)))
# -------------------------------------------------- copper ring
TAU=.39 # ms, L/R of the drawn ring: radius 2.5 cm, 4 mm thick copper at room temperature
def s_ring(t,f):
    a=q('b1')-.2;b=q('b2')-.1;u=ss(a,b,t);c=orb((0,1.3,0),.35-.25*u,.50-.06*u,12.5-1.2*u,26);show(S.s_ring(c,sz(),spp(),f))
    t0=q('b1',1)+2.6;ms=float(np.clip((t-t0)/2.6,0,1))*2.;I=np.exp(-ms/TAU)*ss(q('b1',1)-.3,q('b1',1)+.9,t)
    flow(c,np.array([0,1.5,0]),2.5,.17,I,t,8,1.7,.5,None,4.)
    A=win(t,q('b1',1)+.6,b-.2)
    text('current',800,960,30,'i',tG,A,'r');text('%d%%'%round(100*I),820,962,48,'im',tCY,A)
    text('time',1100,960,30,'i',tG,A,'r');text('%.1f thousandths of a second'%ms,1120,962,40,'im',tW,A)
    return dict(expo=1.35,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- electrons among atoms
CHN=[(0,1.),(2,1.),(-2,1.),(1,2.),(-1,2.),(4,1.),(-4,1.)]
def drude(seed,n,T,rate,v=3.4,flawhit=None):
    """electrons run along open channels; knocks (from jiggle or the flaw) throw them into another channel and speed"""
    r=np.random.default_rng(seed);E=[];K=[];dt=1/48;N=int(T/dt)
    for e in range(n):
        x=r.uniform(-11,11);ch=CHN[e%len(CHN)];y,z=ch;vx=v*r.uniform(.8,1.2);ty,tz=y,z;P=np.zeros((N,3));nx=r.exponential(1/max(rate(0),1e-6))
        for i in range(N):
            tm=i*dt;x+=vx*dt;y+=(ty-y)*min(1,dt*6);z+=(tz-z)*min(1,dt*6)
            if abs(x)>12.5: x-=25*np.sign(x)
            nx-=dt*rate(tm)/max(rate(0),1e-6) if rate(0)>0 else 0
            if nx<0 and abs(x)<8.5:
                nx=r.exponential(1/rate(0));j=int(np.argmin(np.linalg.norm(AT-[x+.4*np.sign(vx),y,z],axis=1)));K.append((tm,j));k=r.integers(len(CHN));ty,tz=CHN[k];vx=v*r.choice([-.75,-.45,.45,.8,1.1,1.2],p=[.16,.12,.17,.2,.2,.15])
            vx+=(v*.75-vx)*dt*.35
            P[i]=(x,y,z)
        E.append(P)
    return np.array(E),K
def atomshot(t,f,c,tl,A,E,K,flaw=1.,X=None,extra=(),dim=1.,eb=1.,hot=1.,base=(.50,.27,.16)):
    X=AT+jig(t,A) if X is None else X;gl=[];i=min(max(int(tl*48),0),E.shape[1]-1) if len(E) else 0
    for e in E:
        p=e[i];g=np.clip((12-abs(p[0]))/2,0,1)*eb
        if g>.02: gl.append(PT.glow(p,(1,0,0),.15,.15,np.array([2.,7.,14.])*g))
    for tk,j in K:
        a=tl-tk
        if 0<=a<.9: gl.append(PT.glow(X[j]+np.array([0,0,.35]),(1,0,0),.36,.36,np.array([2.6,.85,.17])*np.exp(-a*4.5)*hot))
    show(S.s_atoms(c,X,sz(),2,f,(list(gl)+list(extra))[:22],None,flaw,dim=dim,base=base))
    # short trails
    for e in E:
        h=e[max(i-12,0):i+1]
        if len(h)>3 and np.abs(np.diff(h[:,0])).max()<2: xy,z=pj(c,h);line(xy,CB[None]*np.linspace(0,.55,len(h))[:,None]*eb*np.clip((12-abs(h[-1,0]))/2,0,1),np.linspace(1,5,len(h)))
def acam(x,y,d,ty=0.,az=0.,el=0.): return PT.cam((x+d*np.sin(az),y+d*np.sin(el),d*np.cos(az)),(x,y+ty,0),34,.10,d-1)
B0=lambda:q('b2')-.15
def s_drude(t,f):
    a=B0();b=q('c1',2)-.15;tc=q('c1');E,K=lazy('dr',lambda:drude(7,10,b-a+1,lambda s:.75*(1-.93*ss(tc-a,tc-a+3.2,s))))
    A=.17*(1-.9*ss(tc,tc+3.4,t));u=ss(a,b,t);c=acam(1.2-1.6*u,.3,17.5-3.5*ss(a,q('b2',4),t)+2*ss(q('b3'),b,t),0,.22-.40*u,.10)
    atomshot(t,f,c,t-a,A,E,K)
    xy,_=pj(c,AT[FL]);w=win(t,q('b2',3)+.2,q('b2',4)+.5);ring_(xy,64,np.array(tCY)*.8*w);text('a flaw: the wrong atom',xy[0]+80,xy[1]-58,32,'i',tW,w)
    text('blue: electrons',700,1010,30,'i',tCY,win(t,q('b2',1),q('b2',3)),'m');text('copper: atoms',1220,1010,30,'i',(1.,.74,.55),win(t,q('b2',1),q('b2',3)),'m')
    text('flashes: knocks that turn into heat',960,1010,30,'i',tAM,win(t,q('b2',4)+.3,q('b3')+1.6),'m')
    return dict(expo=1.3,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
def ring_(xy,r,col,w=2.):
    th=np.linspace(0,2*np.pi,60);line(np.stack([xy[0]+r*np.cos(th),xy[1]+r*np.sin(th)],1),col,w)
# -------------------------------------------------- Leiden and the graph
def s_leiden(t,f):
    a=q('c1',2)-.15;b=q('c2')-.1;u=ss(a,b,t);c=orb((0,9.4-.8*u,0),.42-.3*u,.04,30-9*u,26,.08);show(S.s_leiden(c,sz(),spp(),f))
    text('seven thin glass tubes of mercury, wired in a row',960,1000,32,'i',tW,win(t,a+2.6,b-.1),'m')
    return dict(expo=1.25,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
def s_graph(t,f):
    clear();a=q('c2')-.1;b=q('c4')-.15;x0,x1,y0,y1=420,1560,850,210
    fx=lambda T:x0+(T-4.0)/.5*(x1-x0);fy=lambda R:y0-R/.15*(y0-y1)
    Rf=lambda T:np.where(T>=4.205,.112+.075*(T-4.205),.112*np.clip((T-4.195)/.01,0,1)**2)
    A=ss(a+.1,a+.8,t);ax=np.array([.32,.38,.48])*A;line([[x0,y0],[x1+30,y0]],ax,1.4);line([[x0,y0],[x0,y1-30]],ax,1.4)
    for T in(4.0,4.1,4.2,4.3,4.4,4.5): line([[fx(T),y0],[fx(T),y0+10]],ax,1.2);text('%.1f'%T,fx(T),y0+48,28,'i',tG,A,'m')
    for R in(0,.05,.10,.15): line([[x0-10,fy(R)],[x0,fy(R)]],ax,1.2);text('%.2f'%R if R else '0',x0-24,fy(R)+9,28,'i',tG,A,'r')
    text('temperature, degrees above absolute zero (kelvin)',(x0+x1)/2,y0+108,30,'i',tG,A,'m');text('resistance (ohms)',x0-60,y1-60,30,'i',tG,A)
    Tn=float(np.interp(t,[a+.7,q('c2',1),q('c2',1)+2.35,q('c2',1)+2.75,q('c2',1,1)+.9],[4.5,4.33,4.206,4.194,4.03]));T=np.concatenate([np.linspace(4.5,4.21,60),np.linspace(4.2095,4.19,60),np.linspace(4.189,4.0,20)]);T=np.append(T[T>Tn],Tn);xy=np.stack([fx(T),fy(Rf(T))],1)
    if len(xy)>3: line(xy,np.array([.25,.95,1.5])*A,4.)
    dots(xy[-1:],[44],[np.array([.7,1.1,1.5])*A]);dots(xy[-1:],[9],[np.array([1.5,1.5,1.5])*A],3)
    w=win(t,q('c3',1)-.1,b-.1);text('0',fx(4.09),y0-70,150,'cb',tAM,w,'m')
    text('mercury, Leiden, October 1911 (curve simplified from the published values)',960,1040,25,'i',tG,win(t,a+.9,b-.1),'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- 1963
def s_coil(t,f):
    a=q('c4')-.15;b=q('d1')-.15;u=ss(a,b,t);c=orb((-3.4,2.7,0),.5-.5*u,.30,17-1.5*u,26);show(S.s_coil(c,sz(),spp(),f))
    o=np.array([0,3.2,0])
    for y in np.linspace(-1.7,1.7,6): flow(c,o,2.52,y,.62*ss(a+.4,a+1.4,t),t+y*2.1,4,1.5,.6,lambda P:(P-o)@(np.array([c[0],0,c[2]]))/np.hypot(c[0],c[2])<-.0,2.6)
    d=37*float(np.clip((t-q('c4')-1.8)/4.2,0,1));I=100*np.exp(-d/365.25/119450);A=win(t,a+1.,b-.2);x=230
    text('Princeton, 1963',x,300,40,'c',tW,A);text('days watched',x,410,28,'i',tG,A);text('%d'%round(d),x,480,64,'im',tW,A);text('current left',x,570,28,'i',tG,A);text('%.5f%%'%I,x,640,64,'im',tCY,A)
    w=win(t,q('c4',1)+.9,b-.2);text('time to fall to about a third:',x,760,28,'i',tG,w);text('more than 100,000 years',x,820,50,'im',tAM,w)
    return dict(expo=1.25,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- cold metal, no knocks
def straight(n,T,v=4.4,seed=3):
    r=np.random.default_rng(seed);tm=np.arange(int(T*48))/48;E=[]
    for e in range(n):
        y,z=CHN[e%len(CHN)];x=((e*9.7+r.uniform(-1,1))%25-12.5+v*tm+12.5)%25-12.5;E.append(np.stack([x,np.full_like(x,y),np.full_like(x,z)],1))
    return np.array(E)
def s_cold(t,f):
    a=q('d1')-.15;b=q('d2')-.1;E=lazy('st',lambda:straight(10,8));u=ss(a,b,t);c=acam(1.6+.5*u,.3,14.5-1.3*u,0,-.12+.14*u,.08);atomshot(t,f,c,t-a,.015,E,[],base=S.NB)
    xy,_=pj(c,AT[FL]);w=win(t,q('d1')+.5,q('d1',1)+.5);ring_(xy,66,np.array(tCY)*.8*w)
    w=win(t,a+.35,b-.15);text('a different metal now: niobium, like the floating ball',960,965,36,'im',tW,w,'m');text('copper has never been seen to superconduct, however cold',960,1022,30,'i',tG,w,'m')
    return dict(expo=1.3,fade=ss(a,a+.4,t)*(1-ss(b-.3,b,t)))
def s_repel(t,f):
    clear();a=q('d2')-.1;b=q('d3')-.15;g=ss(a,a+.5,t)
    s=float(kf(t,(a,330),(q('d2',1)-.1,250),(q('d2',1)+1.7,520),(q('d2',2)+.3,560),(b,240)))/2;y=520
    for sg in(-1,1):
        blob(960+sg*s,y,46,46,CB*.55*g);dots([[960+sg*s,y]],[60],[np.array([.6,1.1,1.6])*g]);dots([[960+sg*s,y]],[15],[np.array([1.3,1.5,1.7])*g],3)
        w=win(t,q('d2',1)+.1,q('d2',2)-.05,.3,.3);arrow((960+sg*(s+60),y),(sg*130,0),np.array(tR)*w*1.1,3.4,24)
        w=win(t,q('d2',2)+1.,b-.1,.4,.3);arrow((960+sg*(s-50),y),(-sg*min(120,s-70),0),np.array(tAM)*w*1.1,3.4,24)
        text('electron',960+sg*s,y+100,32,'i',tCY,win(t,q('d2')+.4,q('d2',2)),'m')
    text('?',960,y-120,110,'cb',tAM,win(t,q('d2',2)+1.3,b-.1),'m')
    return dict(fade=g*(1-ss(b-.3,b,t)))
# -------------------------------------------------- the atoms lean in
def leaner():
    """each atom is a slow oscillator that gets a short kick toward the track as the electron passes (screened pull): u = J sin(w tau);
    the film clock slows down once the trail is there, so that it can be looked at"""
    t0=q('d3')-.15;T1=q('d5')+.2;tm=np.arange(t0,T1,1/24);s=np.cumsum(np.interp(tm,[t0,q('d3',2)+.6,q('d3',3)+.4,T1],[1.,1.,.09,.07]))/24
    tp=lambda x:np.interp(x,[-13,13.5],[q('d3')+.2,q('d3',1)+3.3]);w=np.pi/2/5.2;trk=np.array([0,1.]);d=trk[None]-AT[:,1:];b=np.hypot(d[:,0],d[:,1])
    l=np.linspace(-9,9,721)[None];R=np.sqrt(b[:,None]**2+l*l);J=(b[:,None]/(R**3+.6)*np.exp(-R/1.7)).sum(1);J*=.42/J[b<1.05].max();sp=np.interp(tp(AT[:,0]),tm,s)
    U=np.zeros((len(tm),len(AT),3));f=np.where(s[:,None]>sp[None],np.sin(w*(s[:,None]-sp[None])),0);U[:,:,1:]=(f*J[None])[...,None]*(d/np.maximum(b,1e-6)[:,None])[None]
    return U,np.stack([tm,np.interp(tm,[q('d3')+.2,q('d3',1)+3.3],[-13,13.5]),((tm>q('d3')+.2)&(tm<q('d3',1)+3.3)).astype(float)],1)
def s_lean(t,f):
    a=q('d3')-.15;b=q('d5')-.15;O,H=lazy('ln',leaner);k=min(max((t-a)*24,0),len(O)-1.001);i=int(k);U=O[i]*(1-k+i)+O[i+1]*(k-i);X=AT+U+jig(t,.012)
    u=ss(a,b,t);c=acam(0,.15,14.5-2.2*ss(a,q('d3',4),t)+1.*ss(q('d4'),b,t),0,.15-.26*u,.10);gl=[];E=[]
    # trail of extra positive charge: brightness from how far the ring of atoms has closed in at each place
    xs=np.arange(-9,10,1.5);nr=np.hypot(AT[:,1],AT[:,2]-1)<1.1;sh=np.array([np.average(np.maximum(-(U[nr][:,1]*(AT[nr][:,1])+U[nr][:,2]*(AT[nr][:,2]-1)),0),weights=np.exp(-(AT[nr][:,0]-x)**2/2)) for x in xs])
    tw=ss(q('d3',3),q('d3',4)+1.4,t)
    for x,s_ in zip(xs,sh):
        if s_*tw>.01: gl.append(PT.glow((x,0,1),(1,0,0),1.1,.42,np.array([1.9,.62,.10])*s_*.40*tw*(.85+.15*np.sin(t*2-x))))
    e=[]
    if H[i,2]: e.append((float(np.interp(t,[q('d3')+.2,q('d3',1)+3.3],[-13,13.5])),0.,1.))
    # the second electron comes the other way and is drawn onto the trail
    t2=q('d3',5)-.3;p2=lambda s:(np.interp(s,[t2,q('d3',5,1),q('d4',1)+.3],[13.,-2.2,-3.2]),2.*(1-ss(t2+.3,t2+2.2,s)),1.+.0*s)
    if t>t2: e.append(tuple(float(v) for v in p2(t)))
    t3=q('d4')-.2 # its partner comes back into view: a pair, at arm's length for now
    if t>t3: e.append((float(kf(t,(t3,13.),(q('d4',1)+1.2,4.2),(b,3.4))),0.,1.))
    for p in e: gl.append(PT.glow(p,(1,0,0),.17,.17,np.array([2.,7.,14.])*np.clip((12.5-abs(p[0]))/2,0,1)*1.15))
    show(S.s_atoms(c,X,sz(),2,f,gl,None,0.,base=S.NB))
    for p,sg in[(e[0],-1)] if len(e) and H[i,2] else []:
        P=np.stack([p[0]+sg*np.linspace(1.6,0,14),np.zeros(14),np.ones(14)],1);line(pj(c,P)[0],CB[None]*np.linspace(0,.7,14)[:,None],np.linspace(1,6,14))
    if t>t2 and t<q('d4'):
        ts=np.linspace(t-.3,t,14);P=np.array([p2(max(s,t2)) for s in ts]);line(pj(c,P)[0],CB[None]*np.linspace(0,.7,14)[:,None],np.linspace(1,6,14))
    # plus signs on the nearest atoms
    w=win(t,q('d3',1)+.9,q('d3',2)-.1)
    if w>0:
        m=nr&(abs(AT[:,0])<7);xy,z=pj(c,X[m]+[0,0,.5])
        for p in xy: text('+',p[0],p[1]+14,44,'im',(1.,.92,.8),w,'m')
    text('grey: niobium atoms',960,1010,30,'i',tW,win(t,a+.4,q('d3',1)+.4),'m')
    text('extra positive charge',960,985,34,'i',tAM,win(t,q('d3',4)+.8,q('d4')-.1),'m')
    text('lean and timing exaggerated so you can see them',960,1035,25,'i',tG,win(t,q('d3',1)+.6,q('d4')-.1),'m')
    return dict(expo=1.3,fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- isotopes
ISO=np.array([[198.0,4.177],[199.7,4.161],[200.6,4.156],[200.7,4.150],[202.0,4.143],[203.4,4.126]])
def s_iso(t,f):
    clear();a=q('d5')-.15;b=q('e1')-.15;x0,x1,y0,y1=480,1500,820,230;fx=lambda m:x0+(m-197)/7.4*(x1-x0);fy=lambda T:y0-(T-4.11)/.08*(y0-y1);A=ss(a+.1,a+.8,t);ax=np.array([.32,.38,.48])*A
    line([[x0,y0],[x1+30,y0]],ax,1.4);line([[x0,y0],[x0,y1-20]],ax,1.4)
    for m in(198,200,202,204): line([[fx(m),y0],[fx(m),y0+10]],ax,1.2);text('%d'%m,fx(m),y0+48,28,'i',tG,A,'m')
    for T in(4.12,4.14,4.16,4.18): line([[x0-10,fy(T)],[x0,fy(T)]],ax,1.2);text('%.2f'%T,x0-24,fy(T)+9,28,'i',tG,A,'r')
    text('average weight of the mercury atoms (atomic mass)',(x0+x1)/2,y0+105,30,'i',tG,A,'m');text('superconducting below this temperature (kelvin)',x0-60,y1-55,30,'i',tG,A)
    k=np.polyfit(ISO[:,0],ISO[:,1],1);w=ss(q('d5',1)+2.3,q('d5',1)+4.,t);m=np.linspace(197.6,197.6+6.2*w,20);line(np.stack([fx(m),fy(np.polyval(k,m))],1),np.array([1.,.5,.12])*.55*w,2.4)
    for i,(m,T) in enumerate(ISO):
        g=ss(q('d5',1)-.4+i*.42,q('d5',1)+.1+i*.42,t);r=9+ (m-198)*2.6;ball(fx(m),fy(T),r+7,(.75,.77,.82),g);dots([[fx(m),fy(T)]],[60],[CO*.28*g])
    text('light atoms',fx(198.),y0-34,28,'i',tW,ss(q('d5',1)+.3,q('d5',1)+.9,t),'m');text('heavy atoms',fx(203.4),y0-34,28,'i',tW,ss(q('d5',1)+1.6,q('d5',1)+2.2,t),'m')
    text('measured in 1950',960,1025,26,'i',tG,A,'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- pairs far apart
def s_far(t,f):
    clear();a=q('e1')-.15;b=q('e2')-.2;r=np.random.default_rng(12);n=2600;X=r.uniform(-1,1,(n,3))*[17,9.5,9];X=X+.12*np.sin(t*.9+r.uniform(0,6,(n,3)));sp=float(kf(t,(a,.55),(q('e1',1)+.0,.55),(q('e1',1)+2.6,5.6)));ro=.16*np.sin((t-a)*.22)
    d=float(kf(t,(a,7),(q('e1',1),8.2),(q('e1',1)+3.,19),(b,20.5)));c=Cam((d*np.sin(ro),.8,d*np.cos(ro)),(0,0,0),36)
    keep=np.linalg.norm(X[:,:2],axis=1)>.6;X=X[keep];hue=r.uniform(0,1,len(X));xy,z=c(X);v=z>1.2;g=np.clip((z-1.2)/2,0,1)*np.exp(-np.maximum(z-d,-3)*.06);show_=ss(q('e1',1)+.2,q('e1',1)+2.4,t)*.85+.15
    dots(xy[v],np.clip(75/z[v],2.6,40),CB[None]*(.55*g[v]*show_)[:,None])
    # other pairs, drawn as faint links of the same length
    A=ss(q('e1',2)+.5,q('e1',2)+2.6,t)
    if A>0:
        for i in range(90):
            p=r.uniform(-1,1,3)*[9,5,4];u=r.normal(size=3);u/=np.linalg.norm(u);w=A*np.clip(A*4-i/30,0,1);bow(c,p-u*5.6,p+u*5.6,np.array([.10,.42,.85])*(.20*w),1.1);e,zz=c(np.stack([p-u*5.6,p+u*5.6]))
            if zz.min()>2: dots(e,95/zz,[CB*.8*w]*2)
    u=np.array([np.cos(.25),np.sin(.25),.15]);u/=np.linalg.norm(u);P=np.stack([-u*sp,u*sp]);bow(c,P[0],P[1],np.array([1.1,.5,.12])*.8,2.6);e,zz=c(P);dots(e,300/zz,[np.array([1.3,.62,.16])]*2);dots(e,60/zz,[np.array([1.6,1.4,1.1])]*2,3)
    w=win(t,q('e1',1)+1.2,q('e1',2)+.1);text('in aluminum, about 5,000 atoms',960,975,34,'i',tAM,w,'m')
    text('about a million pairs in the same space',960,975,34,'i',tCY,win(t,q('e1',2)+1.2,b-.1),'m')
    text('pictured only: a pair is really a spread-out quantum wave, not two dots',960,1030,25,'i',tG,win(t,q('e1',1)+1.2,b-.1),'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
def bow(c,p,q_,col,w):
    u=np.linspace(0,1,26)[:,None];P=p+(q_-p)*u;P=P+np.array([0,1.,0])*(4*u*(1-u))*.10*np.linalg.norm(q_-p);xy,z=c(P)
    if z.min()>1.2: line(xy,col,w)
# -------------------------------------------------- falling into step: one wave
FADE=.93;KX=1.55;OM=2.6
def sheet(t,c,sync,wave,amp=.42,flaws=(),hit=None,gold=1.,clearit=True):
    nx,nz=46,22;r=np.random.default_rng(5);gx,gz=np.meshgrid(np.linspace(-9.6,9.6,nx),np.linspace(-4.6,4.6,nz));gx=gx.ravel();gz=gz.ravel();ph=r.uniform(-np.pi,np.pi,nx*nz);om=OM*(1+(r.uniform(-.45,.45,nx*nz))*(1-sync));y=amp*np.cos(KX*gx-om*t*(1 if 1 else 0)+ph*(1-sync))
    if wave>0:
        n=420;x=np.linspace(-1,1,n)*9.8;XX,ZZ=np.meshgrid(x,x);h=amp*np.cos(KX*XX-OM*t);e=1.;surf((h*e/2.2).astype('f4'),(np.full_like(h,1.)*e*wave).astype('f4'),c,(9.8,4.8),2.2,0,FADE,1.15*wave)
        # hide beyond the strip
    col=np.array([.12,.55,1.1])*(1-sync*gold)+np.array([1.25,.58,.14])*sync*gold;col=np.broadcast_to(col,(nx*nz,3)).copy()
    P=np.stack([gx,y+.05,gz],1)
    if hit is not None:
        i,dy,cc=hit;P[i]+=dy;col[i]=cc
    xy,z=c(P);dots(xy,210/z*(1-.35*wave),col*(1-.45*wave)*np.clip((30-z)/12,.25,1)[:,None]*.8)
    if hit is not None and hit[1][1]>.03: L_=min(hit[1][1],1.);e_,z_=c(P[hit[0]][None]);dots(e_,900/z_,[np.array([1.5,.22,.12])*L_]);dots(e_,240/z_,[np.array([1.8,.9,.7])*L_],3)
    for F in flaws:
        p,z=c([F]);R=.34*c.f/z[0];[ball(p[0,0],p[0,1],R,(.12,.55,.52),1.) for _ in range(2)]
    return P
def scam(t,a,b,d0=17,d1=14,az0=-.35,az1=.25,el=.42): u=ss(a,b,t);az=az0+(az1-az0)*u;d=d0+(d1-d0)*u;return Cam((d*np.sin(az)*np.cos(el),d*np.sin(el),d*np.cos(az)*np.cos(el)),(0,-.3,0),36)
def s_step(t,f):
    clear();a=q('e2')-.2;b=q('f1')-.15;sync=ss(q('e2',1)-.2,q('e2',1)+1.5,t);wave=ss(q('e2',2)+.2,q('e2',2)+2.6,t);sheet(t,scam(t,a,b),sync,wave)
    text('each dot: a pair',960,1000,30,'i',tCY,win(t,a+.6,q('e2',1)),'m');text('one shared wave',960,1000,38,'im',tAM,win(t,q('e2',2)+.9,b-.1),'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
def s_bump1(t,f):
    a=q('f1')-.15;b=q('f1',2)-.15;tk=q('f1',1)+1.5
    def mk():
        E=straight(9,8,3.6,11);tm=np.arange(E.shape[1])/48+a;i=int((tk-a)*48);e=E[1];e[:,1:]=(0,1.);x=np.where(tm<tk,1.6+(tm-tk)*3.6,1.6);y=np.zeros_like(x);k=np.maximum(tm-tk,0);x=x+np.where(tm>tk,.25*k**1.6-.25*(1-np.exp(-6*k)),0);y=y-2*(1-np.exp(-3*k))*(tm>tk);z=np.ones_like(x);E[1]=np.stack([x,y,z],1);return E
    E=lazy('b1',mk);u=ss(a,b,t);c=acam(1.4,.2,14.2-1.2*u,0,.10-.16*u,.08);atomshot(t,f,c,t-a,.10,E,[(tk-a,FL)],hot=1.4)
    text('ordinary metal',960,1000,36,'i',tW,win(t,q('f1',1)-.1,b-.1),'m')
    return dict(expo=1.3,fade=ss(a,a+.4,t)*(1-ss(b-.3,b,t)))
FW=[(1.0,.0,1.1)];HI=None
def s_bump2(t,f):
    clear();a=q('f1',2)-.15;b=q('f2')-.1;c=scam(t,a,b,14.5,12.5,.28,.02,.40);nx,nz=46,22;gx,gz=np.meshgrid(np.linspace(-9.6,9.6,nx),np.linspace(-4.6,4.6,nz));i=int(np.argmin((gx.ravel()-1.0)**2+(gz.ravel()-1.9)**2))
    lift=0
    for tk in(q('f1',2)+2.2,q('f1',3)+.5,q('f1',4)+1.2):
        s=t-tk
        if s>0: lift=max(lift,1.35*np.exp(-s*1.1)*np.sin(min(s*7,np.pi*.5)))
    P=sheet(t,c,1.,.30,hit=(i,np.array([0,lift,.35*lift]),np.array([1.25,.58,.14])*max(1-lift,0)+np.array([3.4,.35,.2])*lift if lift>0 else np.array([1.25,.58,.14])),flaws=[(1.0,.1,1.75)])
    A=win(t,q('f1',3)-.1,b-.1);x=560;m=1500/3.05/1.9
    for y,s,e,col in((880,'energy to break a pair',3.05,tAM),(955,'typical bump at 4 kelvin',.362,tR)):
        text(s,x,y+10,30,'i',tW,A,'r');fill(np.array([[x+30,y-14],[x+30+e*m*ss(q('f1',3),q('f1',3)+1,t),y-14.]]),np.array([[x+30,y+14],[x+30+e*m*ss(q('f1',3),q('f1',3)+1,t),y+14.]]),np.array(col)*A*.8,A)
    text('niobium: about 8 times more than a typical bump',960,1030,26,'i',tG,A,'m')
    return dict(fade=ss(a,a+.35,t)*(1-ss(b-.3,b,t)))
def s_all(t,f):
    clear();a=q('f2')-.1;b=q('f3')-.1;c=scam(t,a,b,13,16.5,-.05,-.4,.38);sheet(t,c,1.,1.,flaws=[(-5.,.1,1.),(-1.5,.1,-1.6),(2.,.1,2.4),(5.6,.1,-.6),(.6,.1,.6)])
    text('flaws',c([(2.,.1,2.4)])[0][0,0]+60,c([(2.,.1,2.4)])[0][0,1]+60,30,'i',tCY,win(t,a+.4,q('f2',1)+.6))
    return dict(fade=ss(a,a+.35,t)*(1-ss(b-.3,b,t)))
# -------------------------------------------------- the ring lock
def ringwave(t,c,N,A,col,cut=0.,al=1.,R=3.):
    th=np.linspace(0,2*np.pi,721)+np.pi*.5*0+np.pi/2;s=th-np.pi/2;h=A*np.cos(N*s-(0 if cut else 1)*t*1.5+ (0 if cut else 0));P=np.stack([R*np.cos(th),h,R*np.sin(th)],1);B=P.copy();B[:,1]=0;xy,z=c(P);b,_=c(B);dep=np.clip((13-z)/6,.12,1)
    line(b,np.array([.10,.16,.26])*al,1.4)
    k=slice(None,None,6);g=(np.array(col)[None]*.10*al*dep[k][:,None]);L=np.stack([xy[k],b[k]],1);line(np.linspace(L[:,0],L[:,1],3,axis=1),g[:,None,:],1.2)
    line(xy,np.array(col)[None]*dep[:,None]*al,4.6);dots(xy[::3],26,np.array(col)[None]*.16*dep[::3][:,None]*al);return xy
def s_lock(t,f):
    clear();a=q('f3')-.1;b=q('g1')-.15;u=ss(a,b,t);az=-.25+.5*u;el=.50;d=11.5;c=Cam((d*np.sin(az)*np.cos(el),d*np.sin(el),d*np.cos(az)*np.cos(el)),(0,.1,0),36);G=np.array([1.2,.55,.13]);t5=q('f3',2)+.75;th=q('f3',3)-.05;t6=q('f3',4)-.1
    w6=1-ss(t5-.2,t5+.1,t)+ss(t6-.2,t6+.3,t);w5=ss(t5-.1,t5+.2,t)*(1-ss(th-.1,th+.2,t));wh=ss(th,th+.3,t)*(1-ss(t6-.3,t6,t))
    if w6>0: ringwave(t,c,6,.62,G,0,w6)
    if w5>0: ringwave(t,c,5,.62,G,0,w5)
    if wh>0:
        xy=ringwave(t,c,5.5,.62,np.array([1.1,.30,.16]),1,wh);p=(xy[0]+xy[-1])/2;ring_(p,95,np.array(tR)*wh,2.4);text('the ends do not meet',p[0]+120,p[1]+80,34,'i',tR,wh)
    lab=win(t,q('f3',1)+1.6,b-.2)
    text('6 waves' ,960,960,54,'cb',tAM,lab*w6*win(t,q('f3',1)+1.5,q('f3',5)+.0),'m');text('5 waves',960,960,54,'cb',tAM,w5,'m');text('5½ waves',960,960,54,'cb',tR,wh,'m')
    text('drawn with six; in a real magnet coil, there can be billions or more',960,1025,27,'i',tG,win(t,q('f3',4),b-.2),'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- back to the ball
def s_ball2(t,f):
    a=q('g1')-.15;b=q('h1')-.15;u=ss(a,b,t);ballshot(t,f,.75-1.0*u,.22-.14*u+.1*np.sin(u*3),13.2+.6*u,1.,.9*ss(a+.5,a+2.5,t)*(1-.0*u))
    text('violet: its magnetic field (calculated)',960,1000,30,'i',(.72,.76,1.),win(t,a+1.4,q('g1',2,1)),'m')
    text('kept at 4 degrees above absolute zero with liquid helium',960,1000,30,'i',tW,win(t,q('g2',2)-.1,b-.2),'m')
    return dict(expo=1.2,fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- floating magnet
def bw(): return lazy('bw',lambda:dict(np.load('cache/bowl.npz')))
def s_float(t,f):
    D=bw();a=q('h1')-.15;b=q('i1')-.2;h0=float(D['h']);z0=float(D['z0']);HS=D['HS'];rest=z0-np.sqrt(3.4**2-1.1**2)+.31
    s=float(kf(t,(a+.2,1.),(q('h1',2)+1.2,.0)));bob=.05*np.exp(-max(t-q('h1',2)-1.2,0)*.5)*np.sin((t-q('h1',2)-1.2)*5.)*(t>q('h1',2)+1.2);h=h0+s*(HS[-1]-h0)*.98+bob
    ta=q('h2',2)+.35;die=ss(q('h2',2)-.1,q('h2',2)+1.1,t);tf=ta+.45;fall=max(t-tf,0)/.42;hh=h-(h0-rest)*min(fall**2,1)
    bnc=max(t-tf-.42,0);hh+=.10*abs(np.sin(bnc*9))*np.exp(-bnc*7) if bnc>0 else 0
    u=ss(a,b,t);az=.55-.75*u;c=orb((0,YB+.35,0),az,.24+.14*ss(q('h1',1)-1,q('h1',1)+2,t)-.20*ss(q('h1',3),q('h1',4)+.6,t)+.16*ss(q('h2'),q('h2',2),t),14.2-1.6*ss(a,q('h1',4),t),26)
    show(S.s_bowl(c,hh,sz(),spp(),f));on=1-die;o=np.array([0,YB+z0,0])
    def hid(P):
        e=c[:3];d=P-e;L=np.linalg.norm(d,axis=-1);d=d/L[...,None];oc=e-o;out=np.zeros(L.shape,bool)
        for R in(3.7,3.4):
            bb=(d*oc).sum(-1);qq=bb*bb-oc@oc+R*R;sq=np.sqrt(np.maximum(qq,0))
            for sg in(-1,1): r_=-bb+sg*sq;y=e[1]+d[...,1]*r_;out|=(qq>0)&(r_>0)&(r_<L-.05)&(y<YB-(.0 if R<3.5 else .15))
        for xm in np.linspace(-.95,.95,7): out|=hid_sphere(c,P,np.array([xm,YB+hh,0]),.29)
        return out
    # skin currents
    k=float(np.interp(hh if t<ta else h0,HS,np.arange(len(HS))));i=min(int(k),len(HS)-2);w=k-i;K=(D['KK'][i]*(1-w)+D['KK'][i+1]*w);C_=D['c'];N_=D['n'];inn=(N_[:,2]>.2)&(np.linalg.norm(K,axis=1)>0);p=np.stack([C_[:,0],YB+C_[:,2],-C_[:,1]],1)[inn];v=np.stack([K[:,0],K[:,2],-K[:,1]],1)[inn];m=np.linalg.norm(v,axis=1);mk=lazy('kmax',lambda:np.linalg.norm(D['KK'][0],axis=1).max());v=v/m[:,None];g=np.clip(m/mk,0,1)**.8*on
    r=np.random.default_rng(2);ph=r.uniform(0,1,len(p));fr=(ph+t*.9)%1;us=np.linspace(-.5,.5,6)[None,:,None]*.42;Q=p[:,None]+v[:,None]*(us+(fr[:,None,None]-.5)*.5);Q[...,1]+=.03;xy,z=pj(c,Q);vis=~hid(Q);e=np.sin(np.pi*fr)*g*np.clip((YB-.10-p[:,1])/.15,0,1)
    ok=e>.02
    if ok.any(): line(xy[ok],(CB[None]*(e[ok]*1.25)[:,None])[:,None,:]*(np.linspace(.2,1,6)[None]*vis[ok])[...,None],2.4)
    # field lines
    L=(D['L'][i]*(1-w)+D['L'][i+1]*w) if t<ta+9 else 0;F=D['free'].copy();F[...,2]+=hh-h0;Lm=L.copy();Lm[...,2]+=(hh-h0) if t>ta else 0;L=Lm*on+F*(1-on)
    def okl(j): Lj=D['L'][j];return ((np.abs(np.linalg.norm(Lj-[0,0,z0],axis=-1)-3.55)<.15)&(Lj[...,2]<0)).sum(1)<4 # drop the few traced lines that slipped into the lead wall
    keep=(okl(i)*(1-w)+okl(i+1)*w)[:,None] if t<ta else 1.
    P=np.stack([L[...,0],YB+L[...,2],-L[...,1]],-1)[:,::3];xy,z=pj(c,P);A=.30*ss(q('h1')+1.0,q('h1')+2.4,t)*(1-ss(q('i1')-1.2,q('i1')-.6,t));gg=(.4+.6*(np.sin(np.arange(P.shape[1])*.5-t*2.6)>.1))[None]*A*keep*~hid(P)
    line(xy,np.array([.42,.48,1.])[None,None]*gg[...,None],1.4)
    text('violet: magnetic field     blue: currents in the skin of the lead (both calculated)',960,1000,28,'i',tG,win(t,q('h1',1)+1.5,q('h2')-.3),'m')
    T=float(np.interp(t,[q('h2')-.1,q('h2',2)],[4.2,6.8]));W=win(t,q('h1')+.4,b-.3);text('lead bowl',300,300,30,'i',tG,W);text('%.1f degrees'%T,300,362,52,'im',tCY if T<6.75 else tR,W);text('above absolute zero',300,406,28,'i',tG,W)
    text('the fall is slowed down',960,1000,26,'i',tG,win(t,tf,b-.3),'m')
    return dict(expo=1.25,fade=ss(a,a+.45,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- hospital scanner, temperature scale
def s_mri(t,f):
    a=q('i1')-.2;b=q('i2')-.15;u=ss(a,b,t);c=orb((0,9.2,0),.62-.34*u,.12,54-8*u,34,.12);show(S.s_mri(c,sz(),spp(),f))
    o=np.array([0,11,-9.]);A=ss(q('i1',1)-.3,q('i1',1)+.7,t)
    if A>0: # the hidden coils, drawn through the cover
        for zz in(-6,-3,0,3,6):
            for k in range(5):
                th=2*np.pi*k/5+t*1.3+zz;s_=np.linspace(0,1,24);v=th+.7*(s_-1);P=np.stack([7.2*np.cos(v),11+7.2*np.sin(v),-9+np.full(24,zz)],1);xy,z=pj(c,P);line(xy,CB[None]*(s_**2*.55*A)[:,None],3.2)
        text('blue: superconducting coils inside the scanner',960,1000,30,'i',tCY,win(t,q('i1',1),b-.2),'m')
    return dict(expo=1.1,fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
def s_temp(t,f):
    clear();a=q('i2')-.15;b=q('j1')-.15;x0,x1,y=240,1680,560;fx=lambda C:x0+(C+273.15)/(300)*(x1-x0);A=ss(a+.1,a+.7,t)
    n=80;xs=np.linspace(x0,x1,n);u=np.linspace(0,1,n)[:,None];col=(np.array([.08,.40,1.])*(1-u)**1.2+np.array([1.,.42,.10])*u)*A*.8;fill(np.stack([xs,np.full(n,y-11.)],1),np.stack([xs,np.full(n,y+11.)],1),col,1.)
    M=[(-273.15,'absolute zero','−273 °C',1,q('i2')-.3),(-269,'mercury','−269 °C',-1,q('i2')+.2),(-264,'niobium','−264 °C',1,q('i2')+.7),(-140,'best from 1993','−140 °C',-1,q('i2',1)+.8),(-122.2,'record, 2026','−122 °C',1,q('i2',1)+2.4),(-89.2,'coldest air on Earth','−89 °C',-1,q('i2',1)+4.8),(20,'your room','20 °C',1,q('i2')+.4)]
    off={'absolute zero':(-70,70),'mercury':(-10,70),'niobium':(90,150),'best from 1993':(-40,70),'record, 2026':(0,90),'coldest air on Earth':(90,70),'your room':(0,70)}
    for C,s,v,sg,tm in M:
        g=ss(tm,tm+.5,t)*A;dx,dy=off[s];x=fx(C);hot='record' in s;cl=tAM if hot else tW;line([[x,y+sg*14],[x+dx*.6,y+sg*(dy-8)]],np.array(cl)*.45*g,1.2);yy=y+sg*dy+(24 if sg>0 else -34);text(s,x+dx,yy,38 if hot else 30,'im' if hot else 'i',cl,g,'m');text(v,x+dx,yy+(42 if hot else 36),32 if hot else 26,'i',tG,g,'m');dots([[x,y]],[34 if hot else 20],[np.array(cl)*g]);
    text('superconductors work only below their mark',960,160,34,'i',tW,win(t,q('i2')+.3,b-.2),'m')
    w=win(t,q('i2',1)+3.0,b-.2);text('the record holder is a ceramic of mercury, barium, calcium, copper and oxygen',960,915,28,'i',tG,w,'m');text('it was made by squeezing it hard, and it is ruined if it warms up too far',960,958,28,'i',tG,w,'m')
    return dict(fade=ss(a,a+.4,t)*(1-ss(b-.35,b,t)))
# -------------------------------------------------- recap
def s_re1(t,f):
    a=q('j1')-.15;b=q('j1',1)-.1;u=ss(a,b,t);ballshot(t,f,-.5+.2*u,.30,12.5-.6*u);return dict(expo=1.2,fade=ss(a,a+.4,t)*(1-ss(b-.25,b,t)))
def s_re2(t,f):
    a=q('j1',1)-.1;b=q('j1',2)-.1;c=acam(0,.1,12,0,.05,.09);O,H=lazy('ln',leaner);U=O[min(int((q('d4')-q('d3')+.15)*24),len(O)-1)];x=6.5-3.4*ss(a,b,t);gl=[PT.glow((v,0,1),(1,0,0),1.1,.42,np.array([1.9,.62,.10])*.17) for v in np.arange(-6,7,1.5)]+[PT.glow((s*x,0,1),(1,0,0),.17,.17,(2.3,8.,16.)) for s in(-1,1)];show(S.s_atoms(c,AT+U+jig(t,.012),sz(),2,f,gl,None,0.,base=S.NB))
    return dict(expo=1.3,fade=ss(a,a+.25,t)*(1-ss(b-.25,b,t)))
def s_re3(t,f):
    clear();a=q('j1',2)-.1;b=q('j1',3,1)-.3;c=scam(t,a,b,15,12.5,-.3,.0,.38);sheet(t,c,ss(a-.8,a+.7,t),ss(a+.3,a+1.4,t),flaws=[(-3.,.1,1.6),(2.6,.1,-.6),(.6,.1,2.6)]);return dict(fade=ss(a,a+.25,t)*(1-ss(b-.3,b,t)))
def s_end(t,f):
    a=q('j1',3,1)-.3;u=ss(a,DUR,t);ballshot(t,f,.45-.3*u,.05+.05*u,11.5+1.5*u,tgt=(0,-1.0,0));text('Superconductivity',960,945,104,'cb',(1,.95,.87),win(t,a+.9,DUR+2,1.),'m',2)
    return dict(expo=1.2,fade=ss(a,a+.6,t)*(1-ss(DUR-1.6,DUR-.2,t)))
SC=[(0,s_open),(q('b1')-.2,s_ring),(B0(),s_drude),(q('c1',2)-.15,s_leiden),(q('c2')-.1,s_graph),(q('c4')-.15,s_coil),(q('d1')-.15,s_cold),(q('d2')-.1,s_repel),(q('d3')-.15,s_lean),(q('d5')-.15,s_iso),(q('e1')-.15,s_far),(q('e2')-.2,s_step),(q('f1')-.15,s_bump1),(q('f1',2)-.15,s_bump2),(q('f2')-.1,s_all),(q('f3')-.1,s_lock),(q('g1')-.15,s_ball2),(q('h1')-.15,s_float),(q('i1')-.2,s_mri),(q('i2')-.15,s_temp),(q('j1')-.15,s_re1),(q('j1',1)-.1,s_re2),(q('j1',2)-.1,s_re3),(q('j1',3,1)-.3,s_end)]
def under(): # soft shade behind captions near the bottom
    A=max([min(q_[6],1) for q_ in QT if q_[2]>870 and q_[2]<1070]+[0])
    if A>.01: fb.use();add();x=np.array([0,1920.]);top=770. if any(q_[2]<940 and q_[2]>870 for q_ in QT) else 860.;ym=(top+1080)/2;L=lambda y:np.stack([x,np.full(2,y)],1);F3(L(top),L(ym),0,.5*A);F3(L(ym),L(1080.),.5*A,.72*A)
def F3(a,b,p,q_):
    v=lambda P,al:np.concatenate([P,np.zeros((2,3)),np.full((2,1),al),np.zeros((2,2))],1);A,B=v(a,p),v(b,q_);raw(np.stack([A[0],B[0],A[1],A[1],B[0],B[1]]),0)
def frame(t):
    f=int(round(t*24));QT.clear();s=[fn for a,fn in SC if t>=a][-1];o=s(t,f) or {};under();finish(f,o.get('expo',1.),1.,o.get('bk',.085));flush();k=float(o.get('fade',1.));a=read()
    return a if k>.999 else (a.astype('f4')*k).astype('u1')
