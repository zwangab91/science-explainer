from gfx import *
import stairs as SR
from stairs import GP,HS,RB,SP
FPS=24;TAU=2*np.pi
E_=lambda id,i=0:q(id,i,1)
def cap(s,k,y=1026,x=960): text(s,x,y,21,'i',tG,k*.9,'m')
FL=(.4296,.6139) # where the flash sits on the banana
# ================= A: kitchen, inside the banana, hand
def s_open(t):
    w=ss(0,1.4,t)*(1-ss(11.4,12.4,t));z=1.02*np.exp(kf(t,(0,0),(8.6,.11),(12.4,np.log(5.2)/1.02)))
    u=kf(t,(0,.50),(8.6,.50),(11.8,FL[0]));v=kf(t,(0,.52),(8.6,.52),(11.8,FL[1]));plate('kitchen',u,v,z,1.12*w)
    k=win(t,4.5,8.7,1.0,.8);text('Antimatter',960,300,190,'cb',(1,.985,.95),k,'m')
rg=np.random.default_rng(12)
bgp=np.concatenate([rg.uniform([-9,-5.5,-9],[9,5.5,4],(1700,3))]);bph=rg.uniform(0,TAU,(1700,3))
def _walk(sd=5):
    r=np.random.default_rng(sd);p=np.array([-4.6,-1.5]);a=.42;P=[p.copy()];n=150
    for i in range(n):
        e=1-i/n;a+=r.normal(0,.05+.42*(1-e)**2.2);p=p+.072*np.array([np.cos(a),np.sin(a)]);P.append(p.copy())
    return np.array(P)
WK=next(w_ for w_ in map(_walk,range(400)) if 1.2<w_[-1,0]<2.6 and -.8<w_[-1,1]<.9 and np.abs(w_[:,1]).max()<2.4 and np.hypot(*(w_[-1]-w_[-30]))>.5)
def s_inside(t):
    w=ss(11.5,12.5,t)*(1-ss(21.2,22.0,t));cam=Cam((.5*np.sin(t*.13),.25,11.5-.12*(t-12)),(0,0,0),50)
    fb.use();add();blob(960,540,420,300,np.array([.16,.10,.02])*w*.30)
    P=bgp+.10*np.sin(bph+t*np.array([1.1,.9,1.3]));xy,z=cam(P);sz=cam.px(z);dots(xy,sz*.13,CY*w*np.clip((11/z)**2.5*.10,0,.35)[:,None]);dots(xy,sz*.022,CY*w*np.clip((11/z)**2.5*.6,0,1.3)[:,None])
    # nucleus of potassium: 19 p + 21 n
    c,zz=cam([WK[0][0],WK[0][1],0]);R=cam.px(zz);k=ss(11.8,12.8,t)*w;shake=.02*ss(12.2,13.0,t)*(1-ss(13.1,13.6,t))
    r=np.random.default_rng(3);N=r.standard_normal((40,3));N/=np.linalg.norm(N,axis=1)[:,None];N*=(np.arange(40)/39.)[:,None]**(1/3)*.52;N=N[np.argsort(N[:,2])]
    ty=(np.arange(40)*19//40!=(np.arange(40)+1)*19//40);jx=shake*np.sin(t*70+np.arange(40)[:,None]*[1.3,2.1,0])
    for p,y in zip(N+jx,ty): orb(c+np.array([p[0],-p[1]])*R,R*.17,np.array([.75,.20,.12]) if y else np.array([.22,.26,.34]),0,k*(.55+.45*(p[2]+.5)),t,.12)
    t0,t1=13.1,17.6;s=np.clip((t-t0)/(t1-t0),0,1)
    s=1-(1-s)**1.6;f=s*(len(WK)-1);i=int(f)
    XY,_=cam(np.c_[WK,np.zeros(len(WK))])
    if t>t0:
        P=np.vstack([XY[:i+1],XY[min(i+1,len(XY)-1)]*(f-i)+XY[i]*(1-f+i)]) if i<len(XY)-1 else XY
        fade=w*(1-.6*ss(t1,t1+1.6,t));
        if len(P)>2: line(P,AM*np.linspace(.15,.9,len(P))[:,None]*fade,2.2)
        if t<t1+.35:
            e=XY[-1]+np.array([26,-20])*(1-ss(t1-1.,t1+.3,t))*3;k2=w*(1-ss(t1+.25,t1+.35,t));orb(e,20,CY,-1,k2*ss(t1-1.6,t1-.9,t),t);orb(P[-1],20,AM,1,k2,t)
        flash(c,60,np.exp(-(t-t0)*4)*w*.6)
    T=t1+.32
    if t>T: a=t-T;flash(XY[-1],120,np.exp(-a*3.2)*w);ray(XY[-1],(.83,-.55),a*620,w);ray(XY[-1],(-.83,.55),a*620,w)
    text('potassium nucleus',c[0],c[1]+120,26,'i',tG,win(t,12.4,16)*w,'m');text('antimatter',*(cam([WK[60][0],WK[60][1],0])[0]+[-10,-70]),36,'i',tAM,win(t,14.6,17.7)*w,'m')
    text('gamma ray',XY[-1][0]+250,XY[-1][1]-245,26,'i',(.80,.78,1.),win(t,18.6,21)*w,'m');text('gamma ray',XY[-1][0]-330,XY[-1][1]+150,26,'i',(.80,.78,1.),win(t,18.6,21)*w,'m')
    cap('Inside the banana, hugely magnified and simplified. Sizes not to scale.',win(t,12.8,21)*w)
def kflash(t,T,M,w=1.,n='kitchen_fl',box=(-1,0,2,0),d=(.90,-.43),amt=1.):
    a=t-T
    if a<-.05: return
    k=ss(-.05,.03,a)*np.exp(-max(a,0)*2.4)*w*amt
    if k>.003: plate(n,M.u,M.v,M.z,2.6*k,1,(.85,.9,1.25),box)
    p=M(FL);flash(p,60*M.z,k*.8);d=np.array(d);ray(p,d,a*900,w*(1-ss(1.6,2.4,a)));ray(p,-d,a*900,w*(1-ss(1.6,2.4,a)))
def s_back(t):
    w=ss(21.2,22.0,t)*(1-ss(23.6,24.2,t));M=plate('kitchen',.5,.52,1.10+.01*(t-21),1.0*w);kflash(t,22.2,M,w)
def s_hand(t):
    w=ss(23.6,24.3,t)*(1-ss(27.8,28.5,t));M=plate('hand',.5,.52,1.03+.018*(t-24),.80*w,1.,(1.,.95,.92))
    a=t-25.95;p=M((.40,.60));k=ss(-.05,.03,a)*np.exp(-max(a,0)*2.2)*w
    if a>-.05: fb.use();add();blob(*p,90,70,np.array([1.,.28,.12])*k*.8);flash(p,42,k);ray(p,(-.72,-.69),a*900,w);ray(p,(.72,.69),a*900,w)
# ================= B: twins
def s_twin(t):
    w=ss(28.0,28.8,t)*(1-ss(44.7,45.6,t));fb.use();add()
    s1=ss(29.5,30.2,t);sp=ss(30.9,32.0,t);X=300*sp;y=470;r=112*(1-.55*ss(38.8,39.9,t))
    # mirrored tracks in a magnetic field (same speed, opposite charge)
    k=ss(38.9,39.8,t)*w;
    if k>0:
        T=max(0,t-39.4);u=np.linspace(0,min(T*2.1,14),420);R=lambda u:235*np.exp(-u*.085)
        th=u;px=np.cumsum(np.r_[0,np.diff(th)]*R(u)*np.sin(th));py=np.cumsum(np.r_[0,np.diff(th)]*R(u)*np.cos(th))
        A=np.stack([960+70+px,690-py],1);B=np.stack([960-70-px,690-py],1)
        for P,c in((A,AM),(B,CY)): line(P,c*np.linspace(.12,1.0,len(P))[:,None]*k,2.6)
        a,b=A[-1],B[-1];pe=np.array([660.,470]);pp=np.array([1260.,470]);m=ss(38.8,39.5,t);pos_e=pe*(1-m)+b*m;pos_p=pp*(1-m)+a*m
        line(np.array([[960,250],[960,540],[960,880.]]),np.array([.3,.36,.5])*.35*k,1.2)
        cap('In a magnet, their paths are mirror images',ss(40.4,41.2,t)*w,1000)
    else: pos_e=np.array([960-X,y]);pos_p=np.array([960+X,y])
    orb(pos_p,r,AM*(1-0)*1.,1,w*sp,t);orb(pos_e,r,CY,-1,w*s1,t)
    k=w*(1-ss(38.6,39.1,t));text('electron',960-X,690,40,'i',tCY,s1*k,'m');text('positron',960+X,690,40,'i',tAM,k*ss(35.5,36.2,t),'m');text('antimatter',960+X,738,30,'ci',tAM,k*ss(37.6,38.2,t),'m')
    k2=k*ss(32.3,33,t);line(np.array([[800,470],[960,470],[1120,470.]]),np.array([.5,.55,.65])*.0,1);text('same mass',960,452,34,'i',tW,k2,'m');text('opposite charge',960,502,34,'i',tW,k*ss(33.8,34.6,t),'m')
# ================= C: paper
_K={}
def K(n,f):
    if n not in _K: _K[n]=f()
    return _K[n]
RED=(.30,.018,.012)
def paper(t,t0,t1,u=.5,v=.5,z=1.05,g=.62):
    w=ss(t0,t0+.8,t)*(1-ss(t1-.7,t1,t));return plate('desk_close',u,v,z,g*w,1.,(1.,.96,.9)),w
def wr(t,a,d): return np.clip((t-a)/d,0,1)
def s_desk(t):
    w=ss(45.0,46.0,t)*(1-ss(49.6,50.6,t));plate('desk_wide',.5+.012*(t-46),.56,1.10+.022*(t-45),.85*w);text('Cambridge, 1928',150,190,64,'c',(1,.97,.9),win(t,46.0,49.8)*w)
def s_eq(t):
    M,w=paper(t,49.6,59.6,.5,.47,1.06+.012*(t-50))
    k=K('dirac',lambda:Ink([('(p',1,0),('0',.55,.16),(' + ρ',1,0),('1',.55,.16),('(σ, p) + ρ',1,0),('3',.55,.16),('mc) ψ = 0',1,0)],0,.12,.265,'m'));ink(M,k,wr(t,50.4,4.4))
    text("Dirac's equation for the electron, as he wrote it in 1928",960,1000,24,'i',(.92,.88,.8),win(t,53.5,58.6)*w,'m')
    ink(M,K('many',lambda:Ink('too many answers!',.35,-.52,.22,'m',RED)),wr(t,57.3,1.2))
def s_room(t):
    M,w=paper(t,58.9,75.9,kf(t,(59,.5),(75,.5)),.5,1.04+.004*(t-59))
    sq=[[-1.35,-.62],[-1.35,.62],[-.11,.62],[-.11,-.62],[-1.35,-.62]];ink(M,K('sq',lambda:Stroke([sq],.026)),wr(t,60.9,1.6))
    ink(M,K('area',lambda:Ink('9 square',-.73,.02,.20,'m')),wr(t,62.2,.6));ink(M,K('area2',lambda:Ink('meters',-.73,-.2,.20,'m')),wr(t,62.7,.5))
    ink(M,K('q',lambda:Ink('?',-.73,.70,.24,'m')),wr(t,63.9,.4),1-ss(65.2,65.5,t))
    ink(M,K('three',lambda:Ink('3 × 3 = 9',.14,.22,.27)),wr(t,65.2,1.0));ink(M,K('m3',lambda:Ink('−3 × −3 = 9',.14,-.28,.27)),wr(t,67.0,2.6))
    ink(M,K('strike',lambda:Stroke([[[.08,-.32],[.8,-.18],[1.62,-.10]],[[.12,-.08],[.9,-.20],[1.6,-.34]]],.03,RED)),wr(t,72.0,.9))
def s_ener(t):
    M,w=paper(t,75.2,87.9,.5,.5,1.05+.006*(t-76))
    ink(M,K('e2',lambda:Ink([('E',1,0),('2',.6,-.36),('  =  ',1,0),('m',1,0),('2',.6,-.36),('c',1,0),('4',.6,-.36),('  +  p',1,0),('2',.6,-.36),('c',1,0),('2',.6,-.36)],0,.52,.30,'m')),wr(t,76.2,2.4))
    ink(M,K('ring',lambda:Stroke([np.stack([-1.05+.19*np.cos(np.linspace(1.2,7.8,40)),.61+.17*np.sin(np.linspace(1.2,7.8,40))],1)],.02,RED)),wr(t,78.0,.7))
    ink(M,K('ep',lambda:Ink('E = + ...',-1.35,-.08,.30)),wr(t,79.6,1.0));ink(M,K('eq1',lambda:Ink('the electron we know',.12,-.08,.165)),wr(t,80.6,1.0))
    ink(M,K('em',lambda:Ink('E = − ...',-1.35,-.62,.30)),wr(t,82.3,1.0));ink(M,K('eq2',lambda:Ink('???',.12,-.62,.30,'l',RED)),wr(t,83.6,.6))
def s_1931(t):
    M,w=paper(t,121.0,136.5,.5,.5,1.05+.005*(t-121))
    ink(M,K('hp',lambda:Ink('hole = proton ?',0,.52,.27,'m')),wr(t,122.4,1.6),1-.0);ink(M,K('st2',lambda:Stroke([[[-1.02,.56],[0,.64],[1.02,.60]]],.03,RED)),wr(t,124.8,.7))
    ink(M,K('mm',lambda:Ink('same mass as the electron',0,.20,.17,'m',RED)),wr(t,125.2,1.2))
    ink(M,K('l1',lambda:Ink('"a new kind of particle, unknown',0,-.14,.19,'m')),wr(t,130.0,2.0));ink(M,K('l2',lambda:Ink('to experimental physics"',0,-.42,.19,'m')),wr(t,132.0,1.7));ink(M,K('l3',lambda:Ink('anti-electron',0,-.86,.32,'m')),wr(t,134.2,1.1))
    text('Paul Dirac, 1931',1690,1010,26,'i',(.95,.9,.82),win(t,130.6,136)*w,'r')
# ================= D: the staircase
T0=93.2;ST_=.62
def fallpos(t):
    """ball hopping down one step each ST_ s; first hop is the big drop from the landing"""
    if t<T0: return np.array([0,GP+RB,-1.3+1.25*ss(90.3,T0,t)*1.0]),-1,0.
    a=t-T0
    if a<.75: u=a/.75;return np.array([0,GP+RB+(0-GP)*u*u,-.05+.55*u]),0,-1.
    n=int((a-.75)/ST_);u=(a-.75-n*ST_)/ST_;y0=-n*HS+RB;y=y0+(.55*4*u*(1-u))-HS*u**2;return np.array([0,y,n+.5+u]),n+1,u*ST_
def s_fall(t):
    w=ss(87.2,88.2,t)*(1-ss(99.4,100.6,t));p,n,since=fallpos(t);fol=ss(T0,T0+1.8,t);sm=fallpos(max(t,T0))[0]
    a=max(0,t-T0-.75);cy=-a/ST_*HS;cz=a/ST_
    tgt=np.array([0,GP-.9,-.2])*(1-fol)+np.array([0,cy-.2,cz+.6])*fol;pos=np.array([2.6,GP+2.9,7.6])*(1-fol)+np.array([4.6,cy+4.0,cz+8.2])*fol
    cam=Cam(pos,tgt,40);L2i=0.;L2=p
    if t>T0+.75: L2i=1.6*np.exp(-since*7)
    SR.seti(-1,0);SR.stairs(cam,t,.62*w*(1-.55*ss(97.8,99.2,t)),hero=p,hc=CY,fogk=5.5+max(0,cz),L2=p-[0,.1,0],L2i=L2i)
    xy,z=cam(p);dots([xy],cam.px(z)*1.1,CY*w*.25)
    if t>T0+.75:
        for j in range(max(0,n-3),n+1):
            tj=T0+.75+(j-0)*ST_
            if t>=tj-.001 and j<=n:
                b=t-tj;P0,_=cam([0,-j*HS+.05,j+.5]);c=(VI*.5+.5);sg=1 if j%2 else -1
                if b<1.4: ray(P0,(sg*.8,-.6),b*700,.9*w*np.exp(-b*2.2),90,34,10,c)
    k=win(t,88.4,93.0)*w;e,_=cam([-2.9,GP,0]);text('energy above zero',330,300,30,'i',tW,k,'m')
    k=win(t,94.4,98.2)*w;text('energy below zero',330,300,30,'i',tW,k,'m')
def s_sea(t):
    w=ss(99.6,100.8,t)*(1-ss(120.9,121.9,t));occ=-1.5+16*ss(102.9,106.4,t)
    pos=kf(t,(100,(3.2,6.4,11.5)),(103,(2.4,6.0,11.2)),(108.2,(1.2,5.6,10.2)),(111.2,(.6,3.0,7.0)),(114,(.5,2.6,6.4)),(121,(1.0,2.7,6.2)));tgt=kf(t,(100,(0,-.2,1.4)),(108.2,(0,.6,.8)),(111.2,(.5,.75,0)),(114,(.6,.62,0)),(121,(.9,.6,0)));cam=Cam(pos,tgt,40)
    TK=109.75;k=ss(TK,TK+1.0,t);hero=np.array([0,GP+RB,-.55])
    hi,hs,push=0,0,ss(113.9,114.6,t)*(1-ss(117.2,117.6,t));hk=-1;h0=None
    if t>=TK:
        hk=0;st=np.clip((t-115.15)/.52,0,3.999);hi=int(st);hs=float(ss(.15,.85,st-hi));hi=min(hi,3)
        u=np.clip((t-TK)/1.1,0,1);hero=np.array([0,RB+(GP+.25)*(1-(1-u)**2)-.25*u**8,.5-1.05*u])
    SR.seti(hk,hi);SR.stairs(cam,t,.62*w,occ1=occ,hs=hs,push=push,hero=hero,fogk=6,L2=(0,.5,.8),L2i=2.2*np.exp(-max(t-TK,0)*3)*(t>=TK))
    H=np.array([(hi+(hs>.5))*SP if t>TK else 0,RB,.5]);xy,z=cam(H);r=cam.px(z)*RB
    a=t-(TK-.55)
    if a>0 and t<TK+.05: d=np.array([.75,.66]);P=cam([0,RB,.5])[0];ray(P-d*760*(1-a/.55)-d*300,d,300,w,150,30,12);
    if t>=TK: flash(cam([0,RB,.5])[0],70,np.exp(-(t-TK)*3.5)*w)
    k=ss(TK+.6,TK+1.4,t)*w*abs(2*hs-1)**.7
    if k>0: th=np.linspace(0,TAU,90);line(np.stack([xy[0]+r*np.cos(th),xy[1]+r*np.sin(th)],1),AM*k*(1.0+.25*np.sin(t*4)),2.4);dots([xy],r*2.2,AM*k*.22)
    text('hole',xy[0],xy[1]-r-24,32,'i',tAM,k*(1-ss(117.6,118,t)),'m')
    kk=ss(118.0,118.8,t)*w;text('+',xy[0],xy[1]+20,64,'ib',tAM,kk,'m');text('acts like a positive charge',xy[0],xy[1]-r-24,32,'i',tAM,kk,'m')
    k=push*w
    if k>0:
        for i in(-4,-3,-2,-1,5,6,7): p,_=cam([i*SP,RB,.5]);arrow((p[0]+26,p[1]),(-52,0),np.array([.9,.95,1.])*k,2.6,16)
        p,_=cam([-2.0*SP,1.15,.5]);text('push the electrons left',p[0],p[1],30,'i',tW,k,'m')
    k=win(t,115.2,118)*w*abs(2*hs-1)**.7
    if k>0: arrow((xy[0]+r+14,xy[1]),(74,0),AM*k*1.2,4,20)
    text('all full',330,300,34,'i',tCY,win(t,105,108.8)*w,'m');cap("Dirac's picture: energy drawn as a staircase",win(t,100.9,108.8)*w)
# ================= E: Anderson
R0=505;PC=R0/7.;CH=np.array([960.,540.])
def droplets(seed,P,dens=26,sig=.022):
    r=np.random.default_rng(seed);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=int(s[-1]*dens*1.0);u=np.sort(r.uniform(0,s[-1],n));p=np.stack([np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])],1)+r.normal(0,sig,(n,2));return p,u,r.uniform(.5,1.35,n),r.uniform(0,1,n)
def arc(p0,phi,R,L,n=200):
    s=np.linspace(0,L,n);a=phi+s/R;return p0+np.stack([R*(np.sin(a)-np.sin(phi)),-R*(np.cos(a)-np.cos(phi))],1)
def clip(P): return P[np.hypot(*P.T)<6.9]
PHI=np.radians(82);PB=np.array([.35,-.3]);PT=PB+.6*np.array([np.cos(PHI),np.sin(PHI)])/np.sin(PHI)
LOW=clip(arc(PB,PHI,14.12,-9)[::-1]);UP=clip(arc(PT,PHI,5.23,14));EV_L=droplets(1,LOW);EV_U=droplets(2,UP)
def px_(p): return CH+np.asarray(p)*PC*[1,-1]
def dtrack(D,k,head=None,age=9.,col=(.86,.93,1.)):
    p,u,r,h=D;m=np.ones(len(p),bool) if head is None else u<head
    if not m.any() or k<=0: return
    g=ss(0,.35,age-0);xy=px_(p[m]+np.stack([np.sin(h[m]*40),np.cos(h[m]*31)],1)*.006*min(age,6));c=np.array(col)*k*(.35+.75*h[m])[:,None];dots(xy,2.6*r[m]+1.2,c*1.2);dots(xy,9*r[m],c*.055)
_r=np.random.default_rng(21);RT=[]
def mk(t0,R,seed,x0=None,ang=None,ch=0):
    r=np.random.default_rng(seed);x=r.uniform(-4,4) if x0 is None else x0;a=-np.pi/2+(r.normal(0,.22) if ang is None else ang)
    # moving down; electrons (ch=-1) curve to the left of the picture, positives to the right (field into the picture)
    s=np.linspace(-9,9,400);phi=a+ch*s/R;d=np.stack([np.cos(phi),np.sin(phi)],1);P=np.cumsum(d,0)*(s[1]-s[0]);P=P-P[200]+[x,0];P=clip(P);return dict(t0=t0,D=droplets(seed+100,P),ch=ch,P=P)
RT=[mk(141.6,1,1),mk(142.8,1,2),mk(143.5,1,3,-2.2),mk(144.7,1,4),mk(145.6,1,5,3.1),mk(146.5,1,6,.6),mk(147.3,1,7,-.8,.1),mk(148.0,1,8,2.0)]
RB_=[mk(151.7,9.,11,-1.4,.12,-1),mk(152.4,13.,12,-3.0,.05,-1),mk(153.7,9.,13,1.4,-.12,1),mk(154.5,13.,14,3.0,-.05,1)]
CHB=Pass('''uniform float w,t,pl,hl;float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ns(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+1.),u.x),u.y);}
float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+7.;a*=.5;}return s;}
void main(){vec2 p=(gl_FragCoord.xy-vec2(960,540))/505.;float r=length(p);vec3 c;if(r<1.){float m=fb(p*2.6+vec2(t*.05,-t*.03)+fb(p*3.+t*.04));c=vec3(.030,.040,.056)*(.35+1.3*m*m*2.)*(1.15-.6*r*r)+vec3(.05,.07,.10)*exp(-pow((p.x+1.02)*2.2,2.))*(.4+m);
float y=abs(p.y)*7.;if(y<.30&&r<.985){float n=fb(vec2(p.x*30.,p.y*160.));c=vec3(.085,.088,.095)*(.6+.8*n)*(1.-.35*smoothstep(.2,.30,y));c+=vec3(.9,.62,.25)*hl*.35;c=mix(vec3(.02),c,pl);}
c*=smoothstep(1.,.975,r);}else{float a=atan(p.y,p.x);float q=(r-1.)/.085;c=vec3(0);if(q<1.){float b=sin(q*3.1416);float l=.35+.65*pow(max(cos(a-2.2),0.),2.)+.5*pow(max(cos(a+.6),0.),12.);c=vec3(.42,.25,.10)*b*l*(.55+.2*fb(vec2(a*20.,r*60.)));}
float e=exp(-(r-1.085)*3.);c+=vec3(.010,.012,.018)*e*step(1.,q);}o=vec4(c*w,0.);}''')
def chamber(t,w,pl=1.,hl=0.): fb.use();add();CHB(fb,w=float(w),t=float(t),pl=float(pl),hl=float(hl))
LC=(.5091,.5211)
def s_lab(t):
    w=ss(135.8,136.9,t)*(1-ss(140.7,141.3,t));z=np.exp(kf(t,(136,.03),(139,.12),(141.3,np.log(4.4))));u=kf(t,(136,.5),(139.4,LC[0]));v=kf(t,(136,.5),(139.4,LC[1]));plate('lab',u,v,z,1.15*w);text('Pasadena, California, 1932',130,1015,56,'c',(1,.96,.88),win(t,137,140.0)*w)
def s_cham(t):
    w=ss(140.7,141.4,t)*(1-ss(197.2,198.2,t));ev=156.5;pr=win(t,182.9,192.0,.6,.6)
    hl=win(t,168.0,170.4,.5,.6);chamber(t,w,1.,hl)
    for L,tm in((RT,149.6),(RB_,156.0)):
        for T in L:
            a=t-T['t0']
            if a>0: dtrack(T['D'],w*np.exp(-a*.22)*(1-ss(tm-.4,tm+.5,t)),None if a>.18 else a/.18*20,a)
    if 149<t<157:
        k=win(t,149.6,156.0)*w
        for i in range(-3,4):
            for j in range(-3,4):
                x,y=i*1.9,j*1.9
                if np.hypot(x,y)<6.2 and abs(y)>.5: p=px_([x,y]);z=9;line(np.array([p+[-z,-z],p,p+[z,z]]),np.array([.35,.4,.55])*k*.35,1.2);line(np.array([p+[-z,z],p,p+[z,-z]]),np.array([.35,.4,.55])*k*.35,1.2)
        text('magnet on',240,250,30,'i',tG,k,'m')
        for T,l,c,c2 in((RB_[0],'electrons',CY,tCY),(RB_[2],'positive particles',AM,tAM)):
            k2=win(t,T['t0']+.2,156)*w;x=350 if c is CY else 1580;e=px_(T['P'][-1]);line(np.array([e,(e+[x+(90 if c is CY else -110),905])/2,[x+(90 if c is CY else -110),905.]]),c*.35*k2,1.2);text(l,x,945,30,'i',c2,k2,'m')
    # the photograph
    k=ss(ev,ev+.15,t)*w
    if k>0:
        dim=1-.35*pr;tint=ss(193,194.6,t);col=np.array([.86,.93,1.])*(1-tint)+np.array([1.,.72,.36])*tint
        dtrack(EV_L,1.35*k*dim,None,t-ev,col);dtrack(EV_U,1.35*k*dim,None,t-ev,col);fl=np.exp(-(t-ev)*3.5);blob(960,540,500,420,np.array([.7,.8,1.])*fl*.5*w)
        text('2 August 1932',1880,120,40,'c',tW,win(t,157.2,160.6)*w,'r')
        # hypotheses
        for a,b,c,tc,s_,lab,pos in((162.2,164.1,CY,tCY,-1,('electron,','coming down?'),(300,330)),(164.05,166.4,AM,tAM,1,('something positive,','going up?'),(300,700))):
            kk=win(t,a,b+.25,.35,.35)*w
            if kk>0:
                P=np.concatenate([LOW,UP]);P=P[::-1] if s_<0 else P;u=np.clip((t-a-.1)/(b-a-.1),0,1);f=u*(len(P)-1);i=int(f);X=px_(P);line(X[:max(i,3)],np.array(c)*.8*kk,3);orb(X[i],19,c,s_,kk,t)
                text(lab[0],pos[0],pos[1],34,'i',tc,kk,'m');text(lab[1],pos[0],pos[1]+42,34,'i',tc,kk,'m')
        kk=win(t,168.2,172.4)*w;text('lead plate',1720,551,34,'i',(1,.86,.6),kk,'m');line(np.array([[1555,540],[1590,540],[1625,540.]]),np.array([1.,.7,.3])*kk*.8,1.6)
        # fitted circles
        kk=win(t,172.6,182.4,.8,.6)*w
        if kk>0:
            for P,ph,R,k3,c in((PB,PHI,14.12,ss(172.6,173.6,t),np.array([.55,.65,.85])),(PT,PHI,5.23,ss(174.4,175.4,t),np.array([1.,.75,.35]))):
                C=P+R*np.array([-np.sin(ph),np.cos(ph)]);aa=np.linspace(ph-np.pi/2-(1.5 if R>9 else 0),ph-np.pi/2+(0 if R>9 else TAU),800);X=C+R*np.stack([np.cos(aa),np.sin(aa)],1);inn=np.hypot(*X.T)<6.9;seg=(np.arange(800)//(9 if R>9 else 8))%2==0
                X=px_(X);L=np.array(c)*kk*k3*.75*seg[:,None]*np.where(inn,.5,1.)[:,None];off=0;line(X+0,L,1.6)
            text('more energy:',1500,800,30,'i',(.72,.80,.95),kk*ss(173,173.8,t));text('gentle bend',1500,838,30,'i',(.72,.80,.95),kk*ss(173,173.8,t))
            text('less energy:',1500,270,30,'i',tAM,kk*ss(175,175.8,t));text('tight bend',1500,308,30,'i',tAM,kk*ss(175,175.8,t))
        a=177.6;kk=win(t,a,182.6,.4,.4)*w
        if kk>0: P=np.concatenate([LOW,UP]);u=ss(a+.1,a+3.0,t);i=int(u*(len(P)-1));X=px_(P);line(X[:max(i,3)],AM*.9*kk,3.4);orb(X[i],22,AM,1 if t>181 else 0,kk,t);text('up, so positive',330,560,36,'i',tAM,win(t,181.0,182.6)*w,'m')
        # proton
        if pr>0:
            kk=pr*w;C0=PT;X=px_(arc(PT,PHI,5.23,.5,20));kp=win(t,185.4,192.,.5,.6)*w;c=np.array([1.,.16,.10]);line(X+[46,0],c*1.6*kp,5);dots([X[-1]+[46,0]],10,c*kp*1.5)
            text('a proton would stop here',X[-1][0]+80,X[-1][1]-34,30,'i',(1.,.55,.48),kp);text('about 0.5 cm',X[-1][0]+80,X[-1][1]+2,24,'i',(1.,.55,.48),kp*.9)
            k5=win(t,189.8,192.0,.4,.5)*w;X=px_(UP);N_=np.gradient(X,axis=0);N_/=np.hypot(*N_.T)[:,None];N_=np.stack([N_[:,1],-N_[:,0]],1);Y=X-N_*34;Y=Y[:int(len(Y)*np.clip((t-189.8)/.9,.03,1))];line(Y,np.array([.6,.9,.7])*k5,2);text('at least 10 times longer',745,330,30,'i',(.72,1.,.82),k5,'m')
        kk=ss(194.2,194.9,t)*w;P=px_(UP[int(len(UP)*.45)]);orb(P,34,AM,1,kk,t);text('positron',P[0]+60,P[1]-34,44,'i',tAM,kk)
        kk=win(t,157.4,197)*w
        for i_,l_ in enumerate(("Computed from Anderson's","published numbers: 63 and","23 million volts, magnet","of 15,000 gauss")): text(l_,50,950+30*i_,21,'i',tG,kk*.9)
# ================= F: annihilation
def s_ann(t):
    w=ss(197.4,198.4,t)*(1-ss(207.4,208.2,t));T=200.95;fb.use();add();r=np.random.default_rng(9);p=r.uniform([0,0],[1920,1080],(160,2));dots(p,1.6,np.array([.4,.5,.8])*(r.random(160)[:,None]**3)*w*.35)
    if t<T+.06:
        u=np.clip((T-t)/3.0,0,1);d=560*u**.62;th=1.1+2.6*(1-u)**2;o=np.array([np.cos(th),.62*np.sin(th)])*(d+34);k=w*(1-ss(T-.02,T+.06,t));orb(np.array([960,520])+o,78,AM,1,k,t);orb(np.array([960,520])-o,78,CY,-1,k,t)
        text('positron',*(np.array([960,520])+o+[0,150]),30,'i',tAM,k*win(t,198.4,200.2),'m');text('electron',*(np.array([960,520])-o+[0,150]),30,'i',tCY,k*win(t,198.4,200.2),'m')
    a=t-T
    if a>0:
        fl=np.exp(-a*4.5)*w;flash((960,520),150,fl*1.5+.10*np.exp(-a*1.2)*w);th=np.linspace(0,TAU,120);R=a*700;line(np.stack([960+R*np.cos(th),520+R*np.sin(th)],1),np.array([.5,.6,1.])*.5*np.exp(-a*2.4)*w,2)
        d=np.array([.93,-.37]);s=a*520 if a<1.2 else 624+(a-1.2)*36
        for g in(1,-1): ray((960,520),d*g,s,w*ss(0,.1,a),230,38,30,(.72,.66,1.),t)
        k=win(t,204.0,207.6)*w;text('gamma ray',1500,205,32,'i',(.82,.80,1.),k,'m');text('gamma ray',420,870,32,'i',(.82,.80,1.),k,'m');text('mass',960,700,44,'c',tW,win(t,202.0,203.6)*w,'m');text('turned into light',960,752,30,'i',tG,win(t,202.8,204)*w,'m')
# ================= G: PET
PE=np.load('cache/pet.npz');_pt=[]
def ptx():
    if not _pt: _pt.extend([tex(256,256,1,'f2',i.astype('f2').tobytes()) for i in PE['im']])
    return _pt
C2=np.array([960.,540.]);RP=300.;RD=430.
def s_scan(t):
    w=ss(207.5,208.4,t)*(1-ss(213.6,214.5,t));z=np.exp(kf(t,(208,.02),(212,.10),(214.5,np.log(3.6))));plate('pet',kf(t,(208,.5),(213,.519)),kf(t,(208,.5),(213,.478)),z,.75*w)
def s_pet(t):
    w=ss(213.7,214.5,t)*(1-ss(223.2,224.1,t));fb.use();add()
    I=ptx();tl=219.4;lv=np.interp(t,[tl,tl+1,tl+2.,tl+3.],[0,1,2,3]);k=ss(tl-.3,tl+.3,t)*w
    a=RP/.86*.86;B=(C2[0]-RP*1.12,C2[1]-RP*1.12,C2[0]+RP*1.12,C2[1]+RP*1.12);S=1.12*RP
    i=int(min(lv,2.999));f=ss(0,1,lv-i)
    if k>0:
        for j,g in((i,1-f),(i+1,f)): QD(fb,s=I[j],b=B,c0=(.07,.16,.62),c1=(1.5,.62,.14),a=float(k*g*.62))
    else: pass
    # head outline
    th=np.linspace(0,TAU,200);line(np.stack([C2[0]+S*.74*np.cos(th),C2[1]+S*.92*np.sin(th)],1),np.array([.35,.5,.75])*.55*w,1.6)
    # detector ring
    n=44;hit=np.zeros(n);px,py,ph=[PE[k_] for k_ in('px','py','ph')]
    tm=217.3+np.concatenate([np.array([0,.45,.85,1.15,1.4]),1.6+3.6*np.linspace(0,1,1495)**.55]);
    hot=ss(214.7,216.6,t)*(1-ss(tl-.2,tl+.6,t))*w
    m=np.arange(1,700);c=C2+np.stack([PE['px'],PE['py']],1)[m]*S;dots(c,5,np.array([1.,.55,.2])*hot*(.5+.5*np.sin(t*5+m))[:,None]*.20)
    dots([C2+np.array([.36,-.36])*S],30,np.array([1.,.55,.2])*hot*.6)
    lf=1-.9*ss(tl+.9,tl+2.6,t)
    act=np.where((t>tm)&(t<tm+2.2))[0]
    if len(act):
        P=C2+np.stack([px,py],1)[act]*S;d=np.stack([np.cos(ph[act]),np.sin(ph[act])],1);rel=(P-C2);b=(rel*d).sum(1);disc=np.sqrt(np.maximum(b*b-(rel**2).sum(1)+RD**2,0));s1=-b+disc;s2=-b-disc;age=t-tm[act];g=np.minimum(age*2600/1000.,1)
        solo=act<5;al=np.where(solo,np.exp(-age*1.1),.16*np.exp(-age*1.3)*lf)*w
        A=P+d*(s1*g)[:,None];Bq=P+d*(s2*g)[:,None];X=np.stack([A,P,Bq],1);line(X,np.array([.62,.58,1.])[None,None]*al[:,None,None],np.where(solo,2.2,1.)[:,None]);dots(P[solo],40,np.array([1.,.9,.9])*(np.exp(-age[solo]*4)*w)[:,None])
        for E in(A,Bq):
            k1=(np.arctan2(E[:,1]-C2[1],E[:,0]-C2[0])%TAU/TAU*n).astype(int)%n;np.add.at(hit,k1,np.where(g>=1,np.exp(-(age-.38)*4)*np.where(solo,1.,.16*lf),0))
    for j in range(n):
        a0,a1=(j+.06)/n*TAU,(j+.94)/n*TAU;aa=np.linspace(a0,a1,6);o=np.stack([np.cos(aa),np.sin(aa)],1);h=min(hit[j],1.2);l=.5+.5*np.sin(-(a0+a1)/2+.6);fill(C2+o*(RD+52),C2+o*(RD+4),np.array([.050,.062,.085])*(1+l*1.6)*w+np.array([.5,.6,1.4])*h*w,.0)
    text('detectors',1445,190,28,'i',tG,win(t,215.0,218.6)*w);text('one pair, one line',1500,860,30,'i',(.82,.80,1.),win(t,217.6,219.5)*w)
    nl=[3e3,3e4,3e5,3e6];N_=int(np.exp(np.interp(t,[tl,tl+3.],[np.log(3e3),np.log(3e6)]))) if t>tl else 0
    if N_: text('lines collected',1500,820,24,'i',tG,k);text(f'{int(float("%.2g"%N_)):,}',1500,876,52,'i',tW,k)
    p=C2+np.array([.36,-.36])*S;kk=ss(222.4,222.9,t)*w;th=np.linspace(0,TAU,60);line(np.stack([p[0]+42*np.cos(th),p[1]+42*np.sin(th)],1),np.array([1.,.8,.5])*kk,2.2);line(np.array([p+[42,-10],p+[250,-60],p+[420,-90.]]),np.array([1.,.8,.5])*kk*.7,1.4);text('tumor',p[0]+432,p[1]-80,34,'i',tAM,kk)
    for i_,l_ in enumerate(('Simulated scan, rebuilt','from the lines alone')): text(l_,130,960+30*i_,21,'i',tG,win(t,219.8,223.4)*w*.9)
# ================= H: antihydrogen
rh=np.random.default_rng(4)
def cloud(n):
    r=rh.gamma(3,.5,n);v=rh.standard_normal((n,3));return v/np.linalg.norm(v,axis=1)[:,None]*r[:,None]
CL=cloud(3600);fr=rh.uniform([-150,-190],[150,190],(70,2));fv=rh.normal(0,26,(70,2))
def atom(c,s,nc,ec,w,t,g=1.):
    a=t*.35;R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);x=CL[:,[0,2]]@R.T;p=np.stack([c[0]+x[:,0]*s,c[1]+CL[:,1]*s],1);dots(p,5.5,ec*w*.16*g);blob(*c,s*1.15,s*1.15,ec*w*.10*g);orb(c,15,nc,0,w,t,.8)
def s_anti(t):
    w=ss(223.4,224.3,t)*(1-ss(231.5,232.2,t));fb.use();add();y=500;L,R=620,1300;bm=win(t,228.2,231.6,.5,.4);g=1+1.5*bm*(.75+.25*np.sin(t*9))
    kl=ss(226.9,227.7,t);xr=960+(R-960)*kl
    if bm>0: xs=np.linspace(0,1920,900);line(np.stack([xs,y+7*np.sin(xs*.09-t*30)],1),np.array([.42,.16,1.])*bm*w*1.2,2.4);line(np.stack([xs,0*xs+y],1),np.array([.42,.16,1.])*bm*w*.10,20)
    atom((xr,y),92,np.array([.22,.45,.95]),AM,w,t,g);atom((L,y),92,np.array([.95,.22,.14]),CY,w*kl,t,g)
    text('antihydrogen',xr,830,40,'i',tAM,w,'m');text('hydrogen',L,830,40,'i',tCY,w*kl,'m')
    text('antiproton + positron',xr,878,26,'i',tG,w*ss(224.6,225.4,t),'m');text('proton + electron',L,878,26,'i',tG,w*kl,'m')
    text('same ultraviolet light, 243 nanometers',960,190,32,'i',(.80,.72,1.),bm*w,'m');cap('Match checked to about 2 parts in a trillion (ALPHA experiment, CERN)',win(t,229,231.6)*w)
def s_drop(t):
    w=ss(231.6,232.3,t)*(1-ss(234.6,235.3,t));fb.use();add();T=232.75;a=max(0,t-T);c=np.array([960,380.])
    for s in(-1,1): line(np.array([[960+s*230,60],[960+s*230,540],[960+s*230,1080.]]),np.array([.35,.45,.65])*.7*w,2.);fill(np.array([[960+s*230,0.],[960+s*262,0.]]),np.array([[960+s*230,1080.],[960+s*262,1080.]]),np.array([.03,.04,.06])*w,0)
    k=1-ss(T-.1,T+.25,t)
    for yy in(150,610): line(np.array([[740,yy],[960,yy+ (26 if yy>400 else -26)],[1180,yy]]),VI*k*w*.9,2.6)
    p=c+fr+fv*np.sin(t*2+fr)*.5*(1 if a==0 else 1)+np.stack([fv[:,0]*a*.6,fv[:,1]*a*.8+.5*620*a*a],1)
    for q0,h in zip(p,fr[:,0]):
        if q0[1]<1100: dots([q0],30,AM*w*.35);dots([q0],8,(AM+.25)*w*1.3)
    arrow((1330,360),(0,250),tW*np.ones(3)*w*ss(T+.1,T+.6,t),4,24);text('gravity',1360,495,34,'i',tW,w*ss(T+.1,T+.6,t));text('antihydrogen',250,390,34,'i',tAM,w)
    for i_,l_ in enumerate(('Simplified. First direct test:','ALPHA-g at CERN, 2023')): text(l_,250,445+30*i_,21,'i',tG,w*.9)
# ================= I: anti-banana, bulb
def s_two(t):
    w=ss(234.7,235.6,t);BM=241.35;br=np.exp(-max(0,t-BM)*.0);sep=ss(235.2,236.4,t);cl=ss(239.4,241.2,t)
    if t<BM+.5:
        # two copies of the same photograph, the right one mirrored
        z=1.;u=.37;cl=float(cl)
        P2(t,w,z,u,cl)
        line(np.array([[960,0],[960,540],[960,1080.]]),(np.array([.9,.85,1.])*(.5+3*cl)*w),1.6+3*cl);dots([[960,y_] for y_ in range(0,1081,60)],60+90*cl,VI*w*(.04+.45*cl))
        text('banana',480,960,44,'i',(1,1,1),win(t,236.2,241.0)*w,'m');text('anti-banana',1440,960,44,'i',(1,1,1),win(t,237.0,241.0)*w,'m')
    a=t-BM
    if a>-.3:
        k=ss(-.3,.15,a)*(1-ss(245.0,246.0,t));W_=k*np.exp(-max(a-.15,0)*3.);fb.use();add();fill(np.array([[0,0],[1920,0.]]),np.array([[0,1080],[1920,1080.]]),np.array([1.,.97,.92])*W_*6,0)
        blob(960,560,300+70*a,250+55*a,np.array([1.,.36,.10])*k*1.0*np.exp(-max(a,0)*.75));blob(960,560,150,130,np.array([1.,.75,.5])*k*1.6*np.exp(-max(a,0)*1.5))
        th=np.linspace(0,TAU,200);R_=max(a,0)*420;line(np.stack([960+R_*np.cos(th),560+R_*np.sin(th)],1),np.array([1.,.8,.6])*k*np.exp(-max(a,0)*1.1),3)
        kk=win(t,243.0,245.7);text('5 megatons',960,560,130,'cb',(1,.97,.92),kk,'m');text('each 120 grams, all of it turned to energy',960,640,30,'i',(.95,.88,.8),kk,'m')
PB2=Pass('''uniform sampler2D s;uniform float z,u,v,g,cl;void main(){vec2 q=uv;q.y=1.-q.y;bool r=q.x>.5;float x=r?1.-q.x:q.x;vec2 p=vec2(u,v)+(vec2(x,q.y)-vec2(.23+.04*cl,.5))/z;vec3 k=texture(s,vec2(p.x,1.-p.y)).rgb;o=vec4(k*g*smoothstep(0.,.0012,abs(q.x-.5)),0.);}''')
def P2(t,w,z,u,cl): fb.use();add();PB2(fb,s=ptex('kitchen'),z=float(z),u=float(u),v=.5,g=float(1.05*w),cl=float(cl))
def s_bulb(t):
    w=ss(245.3,246.4,t)*(1-ss(252.4,253.3,t));on=ss(249.6,249.75,t)*(1-ss(251.9,252.3,t))*(1+.02*np.sin(t*90));z=1.06+.012*(t-246);M=plate('bulb_off',.5,.5,z,1.5*w*(1-on));plate('bulb_on',.5,.5,z,1.0*w*on)
    if on>0: p=M((.5,.33));blob(*p,250,250,np.array([1.,.55,.2])*on*w*.20);blob(*p,80,80,np.array([1.,.7,.35])*on*w*.4)
    text('a year of',340,430,44,'c',tW,win(t,247.9,252.4)*w,'m');text('antiprotons',340,486,44,'c',tW,win(t,247.9,252.4)*w,'m');text('a few seconds',1580,430,44,'c',(1,.9,.75),win(t,250.9,252.5)*w,'m');text('of light',1580,486,44,'c',(1,.9,.75),win(t,250.9,252.5)*w,'m')
    for i_,l_ in enumerate(('Calculated for 400 million','antiprotons an hour and','a 100 watt bulb')): text(l_,130,930+30*i_,21,'i',tG,win(t,248.6,252.4)*w*.9)
# ================= J: ending
def s_modern(t):
    w=ss(252.6,253.6,t)*(1-ss(262.6,263.4,t));gone=ss(254.6,256.2,t);cam=Cam((1.0-.05*(t-253),2.7,6.2+.05*(t-253)),(.9,.9,0),40);SR.seti(0,2)
    H=np.array([2*SP,RB,.5]);SR.stairs(cam,t,.62*w,occ1=30,hero=None,fogk=6,gone=gone);xy,z=cam(H);r=cam.px(z)*RB
    m=ss(255.9,257.4,t);A=xy*(1-m)+np.array([1280,500])*m;Bp=cam([0,GP+RB,-.55])[0]*(1-m)+np.array([640,500])*m;rr=r*(1-m)+118*m
    th=np.linspace(0,TAU,90);line(np.stack([A[0]+rr*np.cos(th),A[1]+rr*np.sin(th)],1),AM*w*(1-m),2.4);orb(A,rr,AM,1 if m>.6 else 0,w*ss(254.8,256.6,t),t);orb(Bp,rr,CY,-1 if m>.6 else 0,w,t)
    k=w*ss(257.2,258,t);text('matter',640,712,40,'i',tCY,k,'m');text('antimatter',1280,712,40,'i',tAM,k,'m')
    k=w*ss(258.4,259.2,t);text('quantum physics + relativity',960,235,46,'c',tW,k,'m')
    for x,c in((640,CY),(1280,AM)): d=np.array([x,500-128.])-[960,262];line(np.array([[960,262]+d*.04,[960,262]+d*.5,[960,262]+d*.93]),np.array(c)*.55*k,1.8)
def s_last(t):
    if t<269.7:
        M,w=paper(t,262.8,269.6,.5,.5,1.06+.01*(t-263));ink(M,K('ep2',lambda:Ink('E = + ...',-1.25,.32,.34)),1.);ink(M,K('em2',lambda:Ink('E = − ...',-1.25,-.38,.34)),1.)
        ink(M,K('f1',lambda:Ink('the world we know',.05,.32,.19)),wr(t,265.5,1.2));ink(M,K('f2',lambda:Ink('antimatter',.05,-.38,.27,'l',RED)),wr(t,267.6,1.2))
    if t>268.9:
        w=ss(268.9,269.8,t)*(1-ss(DUR-1.5,DUR-.15,t));z=1.16-.13*ss(268.9,DUR,t);M=plate('kitchen',.5,.52,z,1.05*w);kflash(t,272.3,M,w,amt=1.15)
SC=[(0,12.45,s_open),(11.5,22.05,s_inside),(21.2,24.25,s_back),(23.6,28.55,s_hand),(28,45.65,s_twin),(45,50.65,s_desk),(49.6,59.65,s_eq),(58.9,75.95,s_room),(75.2,87.95,s_ener),(87.2,100.65,s_fall),(99.6,121.95,s_sea),(121,136.55,s_1931),(135.8,141.35,s_lab),(140.7,198.2,s_cham),(197.4,208.2,s_ann),(207.5,214.5,s_scan),(213.7,224.15,s_pet),(223.4,232.25,s_anti),(231.6,235.35,s_drop),(234.7,246.05,s_two),(245.3,253.35,s_bulb),(252.6,263.45,s_modern),(262.8,400,s_last)]
def frame(t):
    n=int(t*FPS+.5);t-=.18*(t>27) # narration edit moved everything after the hand by 0.18 s
    fb.use();fb.clear();QT.clear();BK=.085
    for a,b,f in SC:
        if a<=t<b:
            f(t)
            if f in(s_open,s_back,s_hand,s_desk,s_eq,s_room,s_ener,s_1931,s_scan,s_last,s_two): BK=.03
            elif f in(s_fall,s_sea,s_modern): BK=min(BK,.06)
    finish(n,1.,1.-ss(DUR-.6,DUR-.25,t),BK);flush()
