from core import *
import eng,os
TAU=2*np.pi;rg=np.random.default_rng(11)
GO=np.array([1.,.50,.10]);BL=np.array([.10,.34,1.]);tGO=(1.,.78,.42);tBL=(.55,.76,1.);LT=np.array([.86,.92,1.])
def lab(s,x,y,k,sz=30,col=tW,f='im',anc='m',tr=0): text(s,x,y,sz,f,col,k,anc,tr)
# ---------- linear (EXR) plates
PL=Pass('uniform sampler2D s;uniform float k,z,a;uniform vec2 c;uniform vec3 tint;void main(){vec2 u=c+(uv-.5)/z;vec3 x=texture(s,u).rgb;o=vec4(x*k*tint,a);}')
_pl={}
def ptex(n):
    if n not in _pl:
        f=f'plates/np/{n}.npy'
        if len(_pl)>60: _pl.pop(next(iter(_pl))).release()
        a=np.load(f).astype('f2');h,w=a.shape[:2];t=ctx.texture((w,h),3,a[::-1].tobytes(),dtype='f2');t.filter=(moderngl.LINEAR,)*2;t.repeat_x=t.repeat_y=False;_pl[n]=t
    return _pl[n]
def plate(n,k,z=1.,c=(.5,.5),a=0.,tint=(1,1,1)):
    if k<=.0005 and a<=0:return
    t=ptex(n);fb.use();add();PL(fb,s=t,k=float(k),z=float(z),c=c,a=float(a),tint=tint)
class BCam(Cam): # Blender camera: z up, focal length on a 36 mm sensor
    def __init__(s,P,G,lens,z=1.,c=(.5,.5)):
        super().__init__(P,G,35,(0,0,1));s.f=1920*lens/36;s.z=z;s.c=c
    def __call__(s,P):
        xy,z=super().__call__(P);cx,cy=s.c[0]*1920,(1-s.c[1])*1080;return (xy-[cx,cy])*s.z+[960,540],z
def boxcam(z=1.,c=(.5,.5)): return BCam((0,-2.75,1.02),(0,0,.44),44,z,c)
def level(n,k,z,c=(.5,.5),fl=0.):
    """sand level n in 0..1, base light k, flash light fl"""
    if n>=.9999 and fl<=0: plate('b_full',k,z,c);return
    if n<=.0001 and fl<=0: plate('b_00',k,z,c);return
    x=np.clip(n,0,1)*24;i=min(int(x),23);u=x-i;nm=lambda p,j:'b_full' if p=='b' and j==24 else f'{p}_{j:02d}'
    for j,w in((i,1-u),(i+1,u)):
        plate(nm('b',j),k*w,z,c)
        if fl>0: plate(nm('f',j),fl*w,z,c)
# ---------- background stars
SV=rg.standard_normal((2600,3));SV/=np.linalg.norm(SV,axis=1,keepdims=True);SM=rg.random(2600)**5;SC=np.array([1.,.86,.7])*(1-(g:=rg.random((2600,1))))+np.array([.72,.84,1.])*g
def stars(k,rot=0.,sc=1.):
    if k<=.002:return
    c,s=np.cos(rot),np.sin(rot);v=np.stack([SV[:,0]*c+SV[:,2]*s,SV[:,1],-SV[:,0]*s+SV[:,2]*c],1);cam=Cam((0,0,0),(0,0,-1),50/sc);m=v[:,2]<-.2;xy,_=cam(v[m]);b=SM[m]
    dots(xy,1.1+1.7*b,SC[m]*(k*(.16+1.5*b))[:,None],3)
# ---------- spiral galaxy, 3-D point disk
NG=16000
def mkgal(sd):
    r=np.random.default_rng(sd);n=NG;R=r.exponential(.30,n).clip(.01,1.35);arm=r.integers(0,2,n)*np.pi;sp=r.normal(0,.34,n)*(.35+.5/(R+.35));th=arm+np.log(R/.05)*2.1*1.+sp;nb=int(n*.22);th[:nb]=r.random(nb)*TAU;R[:nb]=np.abs(r.normal(0,.11,nb))
    P=np.stack([R*np.cos(th),r.normal(0,.018,n)*(1+2.2*np.exp(-R*9)),R*np.sin(th)],1);y=np.exp(-R*4.2)[:,None];c=np.array([1.,.80,.52])*y+np.array([.62,.76,1.])*(1-y);hii=(r.random(n)<.03)&(R>.25);c[hii]=[1.,.35,.45]
    return P,R,c*(r.random(n)**2*1.5+.12)[:,None]*(.45+.9*y)
GAL=[mkgal(s) for s in(1,2,3)]
def rotm(a,b,c):
    ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c);return np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]])@np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]])@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])
def galaxy(x,y,S,k,g=0,inc=1.0,roll=.3,spin=0.,tint=(1,1,1),n=None,grow=1.):
    if k<=.003:return
    P,R,c=GAL[g];n=n or int(np.clip(S*S/5,500,NG));P=P[:n];M=rotm(inc,spin,roll);q=P@M.T*S*grow;xy=np.stack([x+q[:,0],y-q[:,1]],1);t=np.asarray(tint,float);w=k*np.sqrt(NG/n)*.42*np.clip(S/300,.35,1)
    dots(xy,max(1.1,S*.0042),c[:n]*t*w,3 if S<260 else 2);dots(np.array([[x,y]]),S*.55,np.array([1.,.82,.58])*t*k*.16);dots(np.array([[x,y]]),S*.16,np.array([1.,.86,.64])*t*k*.75)
# ---------- wave packet of light leaving a point
def wave(p,ang,s,k,amp=26,lam=44,L=95,col=LT):
    if k<=.003:return
    d=np.array([np.cos(ang),np.sin(ang)]);n=np.array([-d[1],d[0]]);u=np.linspace(-L*2,L*2,160);e=np.exp(-(u/L)**2);xy=np.asarray(p)+d*(s+u)[:,None]+n*(amp*e*np.sin(u/lam*TAU))[:,None];line(xy,np.asarray(col)*(e*k)[:,None],2.4)
def burst(xy,age,S,k,col=LT):
    """flash of light at xy (n,2), age s"""
    a=np.asarray(age,float);m=(a>=0)&(a<.8)
    if not m.any():return
    a=a[m];xy=np.atleast_2d(xy)[m];S=np.broadcast_to(S,(len(m),))[m];e=np.exp(-a*7);dots(xy,S*(.7+2.*a),np.asarray(col)*(k*e*.9)[:,None] if np.ndim(k) else np.asarray(col)*k*(e*.9)[:,None]);dots(xy,S*.24,np.ones(3)*k*(e*2.2)[:,None])
# ==================================================================== 1. two boxes
T0=q('a2',1,1)+.10;T1=q('a3',0)-.45
def lev(t,t0=None,t1=None): t0=T0 if t0 is None else t0;t1=T1 if t1 is None else t1;return 1-float(np.clip((t-t0-.25)/(t1-t0-.25),0,1))
NS=15000;r1=np.random.default_rng(3);SX=(r1.random((NS,2))-.5)*.44;SU=np.sort(r1.random(NS));SMt=np.array([0,-.03,.76])+r1.normal(0,1,(NS,3))*np.array([.075,.07,.055]);SD=r1.uniform(.55,.85,NS);SA=r1.uniform(.10,.34,NS)
def streams(t,cam,t0,t1,k):
    td=t0+SU*(t1-t0-.35);ta=td+SD;u=(t-td)/SD;m=(u>0)&(u<1)
    L=1-np.clip((td-t0-.25)/(t1-t0-.25),0,1)
    for sg,col in((-1,GO),(1,BL)):
        if m.any():
            i=np.where(m)[0];A=np.stack([sg*.33+SX[i,0]*sg,SX[i,1],.008+.478*L[i]],1);M=SMt[i];C=A.copy();C[:,2]=np.maximum(A[:,2],.5)+SA[i]+.18;C[:,0]=A[:,0]*.93
            f=lambda v:((1-v)**2)[:,None]*A+(2*v*(1-v))[:,None]*C+(v**2)[:,None]*M
            v=u[i]**1.35;xy,z=cam(f(v));xb,_=cam(f(np.clip(u[i]-.055,0,1)**1.35));b=np.minimum(1,v*8)*k
            c=np.asarray(col)*b[:,None];line(np.stack([xb,xy],1),np.stack([c*.05,c*1.5],1),1.0)
            dots(xy,2.6,c*1.7,3)
    ag=t-ta;m=(ag>0)&(ag<.5)
    if m.any(): xy,_=cam(SMt[m]);e=np.exp(-ag[m]*11)*k;dots(xy,16,LT*(e*.34)[:,None]);dots(xy,3.2,np.ones(3)*(e*2.2)[:,None])
    c,_=cam(np.array([[0,-.03,.76]]));e=glow(t,t0,t1)*k;dots(c,420,np.array([.55,.70,1.])*e*.26);dots(c,150,LT*e*.5)
def glow(t,t0,t1): return float(ss(t0+.4,t0+1.1,t)*(1-ss(t1-.15,t1+.55,t)))*(.96+.04*np.sin(t*13)*np.sin(t*19))
def s_boxes(t):
    if t>q('a4',1)+.4:return
    zz=1.0+.006*t;d=q('a3',0,1)-.25;u=ss(d,q('a4',1)-.05,t);z=float(np.exp(np.log(zz)*(1-u)+np.log(5.2)*u));k=ss(0,1.4,t)*(1-ss(q('a4',1)-.55,q('a4',1)+.05,t))
    cb=boxcam();tg,_=cb(np.array([[-.33,0,.01]]));tx,ty=tg[0,0]/1920,1-tg[0,1]/1080;w=u*(1-1/z)/(1-1/5.2) if z>1.01 else 0;c=(.5+(tx-.5)*w,.5+(ty-.5)*w)
    g=glow(t,T0,T1) if T0<t<T1+.6 else 0;level(lev(t),1.35*k*(1-.35*min(1,g)),z,c,fl=4.2*g*k)
    if T0-.1<t<T1+1: streams(t,boxcam(z,c),T0,T1,k)
    if u>0:
        g4,_=boxcam(z,c)(np.array([[-.36,-.03,.008],[-.335,.02,.008],[-.315,-.04,.008],[-.29,.0,.008]]));kk=k*float(ss(.15,.6,u));dots(g4,9*z/2,GO*kk*.55);dots(g4,.55*z,np.array([1.,.78,.40])*kk*2.4,3)
    cm=boxcam(z,c);n=fin(t,q('a1',1)-.1,T0-.1)
    for sx,col in((-.33,tGO),(.33,tBL)): p,_=cm(np.array([[sx,0,.60]]));lab('1,000,000,000 grains',p[0,0],170,n,40,col)
def fin(t,a,b,i=.5,o=.5): return win(t,a,b,i,o)
def s_grains(t):
    a=q('a4',1)-.55;b=q('b1',0)-.15;w=float(ss(a,a+.6,t)*(1-ss(b-.5,b+.1,t)))
    if w>0:
        z=1.02+.022*(t-a);dk=ss(q('a5',0,1)+.1,q('a5',0,1)+1.0,t);plate('grains',1.25*w*(1-.62*dk),z,(.5,.5+.02*dk));k=win(t,q('a5',0,1)+.35,b+.1,.8,.5);text('Why Is There Something?',960,300,132,'cb',tW,k,'m')
# ==================================================================== 2. twins, pairs
def tw(cam,P,R,col,w,foc=None): halo(cam,P,R*2.3,np.asarray(col)*.22*w);balls(cam,P,R,col,w,emit=.16)
def s_twins(t):
    a=q('b1',0)-.2;b=q('b2',0)+.1;w=win(t,a,b,.6,.6)
    if w<=0:return
    stars(.35*w,t*.01);cam=Cam((0,0,15),(0,0,0),40);bl=ss(q('b1',2)-.15,q('b1',2)+.7,t);tt_=ss(q('b1',3)-.1,q('b1',3)+.7,t);bob=.08*np.sin(t*1.3)
    x=-3.6;y0=.9*tt_;R=1.25-.2*tt_
    tw(cam,np.array([[x*(.0+1*bl),y0+bob,0]]),R,GO,w)
    if bl>.01: tw(cam,np.array([[3.6*(.0+bl),y0+bob,0]]),R*bl,BL,w*bl)
    if tt_>.01: tw(cam,np.array([[-3.6,-2.55-bob,0]]),.46*tt_,GO,w*tt_);tw(cam,np.array([[3.6,-2.55-bob,0]]),.46*tt_,BL,w*tt_)
    X=lambda v:cam(np.array([v]))[0][0]
    p=X([x*bl,0,0]);lab('MATTER',p[0],150,w*ss(a+.6,a+1.2,t),34,tGO,tr=7);lab('ANTIMATTER',X([3.6,0,0])[0],150,w*ss(q('b1',2)+.3,q('b1',2)+.9,t),34,tBL,tr=7)
    for sx,c1,c2,n1,n2 in((-3.6,'+','−','proton','electron'),(3.6,'−','+','antiproton','positron')):
        pp=X([sx,y0+bob,0]);pe=X([sx,-2.55-bob,0]);k=tt_*w;lab(c1,pp[0],pp[1]+30,k,88,(1,1,1),'im');lab(c2,pe[0],pe[1]+17,k,48,(1,1,1),'im');sd=-1 if sx<0 else 1
        lab(n1,pp[0]+sd*230,pp[1]+10,k,32,tW,'i','r' if sd<0 else 'l');lab(n2,pe[0]+sd*230,pe[1]+10,k,32,tW,'i','r' if sd<0 else 'l')
    lab('sizes not to scale',960,1010,tt_*w*.8,28,(.72,.77,.86),'i')
def s_pair(t):
    a=q('b2',0)-.1;b=q('c1',0)+.1;w=win(t,a,b,.6,.5)
    if w<=0:return
    stars(.35*w,t*.01);cam=Cam((0,0,15),(0,0,0),40);tb=q('b2',1)+1.55;td=q('b2',3)+2.1
    e=ss(a+.2,tb-.1,t)*(1-ss(tb,tb+.5,t));pl=1+.12*np.sin(t*17);c0=np.array([960.,540.])
    if e>.003: dots(c0,330*pl,np.array([.55,.70,1.])*e*w*.5);dots(c0,90*pl,LT*e*w*2.2);[wave(c0,g_,-(1-((t*.55+i*.21)%1))*620,e*w*1.0*np.sin(np.pi*((t*.55+i*.21)%1))) for i,g_ in enumerate((.3,1.5,2.7,3.9,5.1))]
    burst(c0[None],np.array([t-tb]),260,1.3*w)
    # pair: out on mirror-image arcs, then back
    if tb<t<td+.02:
        T=td-tb;u=(t-tb)/T;v=u if u<.5 else 1-u;s=np.sin(np.pi*u)**.8*3.7;y=1.5*np.sin(TAU*u)
        for sg,col in((-1,GO),(1,BL)):
            us=np.clip(u-np.linspace(.13,0,40),0,1);P=np.stack([sg*np.sin(np.pi*us)**.8*3.7,1.5*np.sin(TAU*us),0*us],1);xy,_=cam(P);line(xy,np.asarray(col)*(np.linspace(0,.8,40)*w)[:,None],7);tw(cam,np.array([[sg*s,y,0]]),.62*min(1,(t-tb)*4),col,w)
    ag=t-td
    if ag>0:
        burst(c0[None],np.array([ag]),420,1.8*w);dots(c0,900,np.array([.5,.65,1.])*w*.25*np.exp(-ag*3))
        for g_ in(.35,.35+np.pi): wave(c0,g_,60+ag*760,w*1.2,34,52,120)
    lab('energy',960,820,fin(t,a+.5,tb-.1),34);k=fin(t,q('b2',2)-.05,td-.2);lab('one of each',960,900,k,36)
# ==================================================================== 3. soup
NE_=2600;r3=np.random.default_rng(21);c0_=q('c1',0)-1.;cF=q('c2',1)+.4;cE=q('c2',2,1)+.7
EB=np.sort(np.r_[c0_-1.5+r3.random(NE_)*(cF-c0_+1.5)]);EP=(r3.random((NE_,3))*2-1)*np.array([11.5,6.6,7.5]);ED=r3.standard_normal((NE_,3));ED/=np.linalg.norm(ED,axis=1,keepdims=True);EN=np.cross(ED,r3.standard_normal((NE_,3)));EN/=np.linalg.norm(EN,axis=1,keepdims=True)
EL=r3.uniform(.8,1.9,NE_);late=EB+EL>cF-.6;EL[late]=np.maximum(EL[late],cF-.4-EB[late]+(cE-cF+.4)*r3.random(late.sum())**1.35);ES=r3.uniform(.45,1.1,NE_)*(1+.5*late)
def s_soup(t):
    a=q('c1',0)-.45;b=q('c4',0)+.15;w=win(t,a,b,.7,.6)
    if w<=0:return
    cool=ss(cF-1.2,cE,t);cam=Cam((1.4*np.sin(t*.13),.5*np.sin(t*.1),16.5-1.5*ss(a,cE,t)),(0,0,0),42);fog(t*1.3,w*(.34*(1-cool)+.012),HOT*.35*(1-.7*cool),np.array([.75,.85,1.1])*.8)
    u=(t-EB)/EL;m=(u>0)&(u<1);i=np.where(m)[0]
    if len(i):
        s=np.sin(np.pi*u[i])**.75*ES[i];y=np.sin(TAU*u[i])*ES[i]*.45;C=EP[i];Q=np.r_[C+ED[i]*s[:,None]+EN[i]*y[:,None],C-ED[i]*s[:,None]+EN[i]*y[:,None]];n=len(i);col=np.r_[np.tile(GO,(n,1)),np.tile(BL,(n,1))];R=np.minimum(1,np.minimum(t-EB[i],(EB+EL)[i]-t)*7);R=np.r_[R,R]*.17
        halo(cam,Q,R*2.4,col*.20*w);balls(cam,Q,R,col,w,emit=.22,focus=np.linalg.norm(cam.pos),ap=.10)
    for tm,S,k in((EB,.40,.40),(EB+EL,.85,.75)):
        ag=t-tm;m=(ag>=0)&(ag<.7)
        if m.any(): xy,z=cam(EP[m]);burst(xy,ag[m],S*cam.f/z,k*w)
    # what is left of a perfect tie: light
    k=ss(cE-1.6,cE+.8,t)*w
    if k>0:
        x=((PHO[:,0]+t*PHV[:,0])%1)*2100-90;y=((PHO[:,1]+t*PHV[:,1])%1)*1240-80;d=PHV/np.linalg.norm(PHV*[2100,1240],axis=1,keepdims=True)*[2100,1240];p=np.stack([x,y],1);c=LT*(k*PHB)[:,None];line(np.stack([p-d*26*(.5+PHB[:,None]),p],1),np.stack([c*0,c*.9],1),1.0)
    lab('only light',960,930,fin(t,q('c3',0)+1.6,b-.2,.6,.4),36);lab('(plus neutrinos, dark matter, and a trace of stray particles)',960,972,fin(t,q('c3',0)+2.1,b-.2,.6,.4),28,(.72,.77,.86),'i')
PHO=r3.random((520,2));an=r3.random(520)*TAU;PHV=np.stack([np.cos(an)*.12,np.sin(an)*.21],1)*r3.uniform(.7,1.2,(520,1));PHB=.12+.75*r3.random(520)**3
# ==================================================================== 4. the count
def s_count(t):
    a=q('c4',0)-.15;b=q('c5',0)-.05;w=win(t,a,b+.35,.6,.5)
    if w<=0:return
    z=1.03+.010*(t-a);plate('b_full',.95*w,z);cm=boxcam(z);r=lambda s,e:float(ss(s,e,t))
    A=int(round(1e9*r(q('c4',1)-.1,q('c4',1)+1.5)**2));tM=q('c4',1)+2.4;B=int(round(1e9*r(tM,tM+1.3)**2))+int(round(4*r(tM+1.7,tM+2.3)))
    for sx,n,col,nm,k in((-.33,B,tGO,'MATTER',r(tM-.2,tM+.2)),(.33,A,tBL,'ANTIMATTER',r(q('c4',1)-.3,q('c4',1)+.1))):
        p,_=cm(np.array([[sx,0,.60]]));k=k*w;x=p[0,0];lab(nm,x,150,k,26,col,tr=6)
        s=f'{n:,}'
        lab(s,x,216,k,58,tW,'ib')
        if n==1000000004: kk=k*ss(tM+2.2,tM+2.6,t);lab('4 extra',x,272,kk,32,tGO)
    lab('quarks and antiquarks, about ten millionths of a second after the start',960,1052,fin(t,q('c4',1)+.4,b+.2)*1.,28,(.72,.77,.86),'i')
def s_birth(t): # four grains -> a galaxy
    a=q('c5',0)-.1;b=q('d1',0)+.15;w=win(t,a,b,.5,.7)
    if w<=0:return
    g=ss(q('c5',1)-.2,q('c5',1)+2.6,t);stars(.75*g*w,.3+t*.01);x4=np.array([[-250,30],[-80,-60],[90,70],[270,-20]],float)
    P,R,c=GAL[0];M=rotm(1.05,.10*(t-a)+1.6*(1-g)+.4,.35);G=P@M.T*470;k4=np.arange(NG)%4;jr=np.random.default_rng(4).normal(0,4.5,(NG,2));h=(np.sin(np.arange(NG)*12.9898)*43758.5453)%1
    e=ss(0,1,np.clip(g*1.5-.5*h,0,1));xy=np.stack([960+(x4[k4,0]+jr[:,0])*(1-e)+G[:,0]*e,530+(x4[k4,1]+jr[:,1])*(1-e)-G[:,1]*e],1);col=GO*.35*(1-e)[:,None]+c*.62*e[:,None];dots(xy,2.2,col*w,2)
    s=(1-ss(.05,.6,g))*w*ss(a,a+.5,t);p=x4+[960,530];dots(p,90,GO*s*.7);dots(p,17,np.array([1.,.75,.4])*s*2.4,3);dots(np.array([[960,530]]),260*g+1,np.array([1.,.82,.58])*g*w*.16);dots(np.array([[960,530]]),75*g+1,np.array([1.,.86,.64])*g*w*.7)
    lab('4 in 1,000,000,000',960,900,fin(t,a+.3,q('c5',1)+.5),40,tGO)
# ==================================================================== 5. the light is still here
def s_light(t):
    a=q('d1',0)-.1;b=q('d2',0)+.1;w=win(t,a,b,.8,.5)
    if w<=0:return
    k=ss(q('d1',1)-.5,q('d1',1)+1.2,t);stars(.6*w,.5+t*.01);galaxy(1450,330,120,.55*w,1,1.2,.5,.2);galaxy(420,760,75,.5*w,2,.7,-.4,.2);galaxy(300,250,40,.45*w,0,1.3,.9,.2);galaxy(1180,820,34,.4*w,1,.4,.2,.1)
    x=((LO[:,0]+t*LV[:,0])%1)*2100-90;y=((LO[:,1]+t*LV[:,1])%1)*1240-80;d=LV*[2100,1240];d/=np.linalg.norm(d,axis=1,keepdims=True);p=np.stack([x,y],1);c=np.array([1.,.86,.66])*(k*w*LB)[:,None];line(np.stack([p-d*(16+34*LB[:,None]),p],1),np.stack([c*0,c*.8],1),1.0)
    lab('light left over from the Big Bang',960,930,fin(t,q('d1',1)+.7,b-.1),36);lab('the cosmic microwave background, drawn so you can see it',960,972,fin(t,q('d1',1)+1.1,b-.1),28,(.72,.77,.86),'i')
LO=r3.random((3600,2));an2=r3.random(3600)*TAU;LV=np.stack([np.cos(an2)*.16,np.sin(an2)*.28],1)*r3.uniform(.7,1.2,(3600,1));LB=.06+.7*r3.random(3600)**4
PCAM=dict(P=(0,-6.2,1.45),G=(-.05,0,.86),lens=58);NP_=12000;po=r3.random((NP_,3));pv=r3.standard_normal((NP_,3));pv/=np.linalg.norm(pv,axis=1,keepdims=True);pt=r3.random(NP_)
def s_box(t):
    a=q('d2',0)-.1;b=q('e1',0)+.05;w=win(t,a,b,.7,.6)
    if w<=0:return
    z=1.0+.006*(t-a);plate('person',1.5*w,z);cam=BCam(PCAM['P'],PCAM['G'],PCAM['lens'],z)
    ff=ss(q('d2',2)-.1,q('d2',2)+2.2,t);tri=lambda v:np.abs((v%2)-1);p=np.stack([tri(po[:,i]*2+pv[:,i]*t*.35) for i in range(3)],1)*1.6+[-.55,-.8,.01];p0=np.stack([tri(po[:,i]*2+pv[:,i]*(t-.05)*.35) for i in range(3)],1)*1.6+[-.55,-.8,.01]
    m=pt<ff
    if m.any(): xy,_=cam(p[m]);xo,_=cam(p0[m]);c=np.array([1.,.88,.70])*w*(.25+.35*po[m,:1]);line(np.stack([xo,xy],1),np.stack([c*0,c],1),.9)
    k=ss(q('d2',1)+.9,q('d2',1)+1.5,t)*w;B=np.array([[.30+.10*np.sin(t*.5),-.2,.95+.08*np.sin(t*.7)]]);xy,_=cam(B);dots(xy,64,GO*k*.9);dots(xy,11,np.array([1.,.72,.35])*k*3.2,3)
    tk=ss(a+1.,a+1.7,t)*w;e1,_=cam(np.array([[-.55,-.8,.0],[1.05,-.8,.0]]));lab('1.6 meters',(e1[0,0]+e1[1,0])/2,e1[0,1]-20,tk*(1-ss(q('d2',1)+.4,q('d2',1)+.9,t)),26,tW)
    lab('1 proton or neutron',xy[0,0],xy[0,1]-44,fin(t,q('d2',1)+1.6,q('d2',2)+.6),30,tGO)
    x=(e1[0,0]+e1[1,0])/2;lab('about 1,700,000,000 particles of light',x,64,ss(q('d2',2)+.6,q('d2',2)+1.3,t)*w,32,(1.,.9,.72));lab('averaged over the whole universe. Each speck stands for about 140,000',x,1050,ss(q('d2',2)+1.2,q('d2',2)+1.9,t)*w*(1-ss(q('d2',3)-.3,q('d2',3)+.2,t)),28,(.72,.77,.86),'i')
    s=ss(q('d2',3)+1.9,q('d2',3)+2.6,t)*w;lab('first moments: 4 extra quarks per billion',x,1050,s,32,tGO)
# ==================================================================== 6. somewhere else?
GX=[(330,300,150,0,1.05,.5),(170,720,95,1,.6,-.3),(640,620,120,2,1.25,.2),(700,200,60,1,.9,.8),(480,900,55,0,.5,.1),(1290,240,110,2,.75,-.5),(1560,560,165,1,1.1,.35),(1180,760,85,0,.5,.7),(1760,240,70,0,1.3,-.2),(1780,870,95,2,.9,.4)]
def s_else(t):
    a=q('e1',0)-.1;b=q('e2',0)+.3;w=win(t,a,b,.7,.7)
    if w<=0:return
    k=ss(q('e1',2)-.1,q('e1',2)+.9,t);same=ss(q('e1',3)-.2,q('e1',3)+.9,t);stars(.55*w,.9+t*.008)
    for i,(x,y,S,g_,inc,ro) in enumerate(GX):
        lf=x<960;c=(GO if lf else BL)*1.3+.35;tc=c*(k*(1-same))+(1-k*(1-same));x2=960+(x-960)*(1+.006*(t-a));y2=540+(y-540)*(1+.006*(t-a));galaxy(x2,y2,S,.8*w,g_,inc,ro,.02*t,tc)
    lab('matter',460,480,w*k*(1-ss(b-.8,b-.3,t)),36,tGO);lab('antimatter?',1420,430,w*k*(1-ss(b-.8,b-.3,t)),36,tBL)
WALL=Pass('''uniform float t,k,anti,wl;
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+vec3(1.7,9.2,3.1);a*=.5;}return s;}
void main(){vec2 p=(uv-.5)*vec2(1.7778,1.);float w=fb(vec3(p*1.7,t*.05));float g=fb(vec3(p*3.2+w*1.3,t*.06+4.));float X=p.x+.20*(fb(vec3(p.y*2.3,3.,t*.05))-.5)+.10*(fb(vec3(p*6.,t*.10))-.5);
float d=smoothstep(.28,.80,g);vec3 A=vec3(1.,.50,.12)*.20,B=mix(A,vec3(.12,.36,1.)*.26,anti);vec3 c=mix(A,B,smoothstep(-.03,.03,X))*(.18+d*1.5);
float q=exp(-abs(X)*42.)*(.55+1.3*d)+exp(-abs(X)*9.)*.20;c+=vec3(1.,.42,.86)*q*wl*(1.1+.15*sin(t*9.+p.y*30.));o=vec4(c*k,1);}''')
def s_wall(t):
    a=q('e2',0)-.3;b=q('f1',0)+.05;w=win(t,a,b,.7,.6)
    if w<=0:return
    gs=ss(q('e2',1)-.4,q('e2',1)+.7,t);wl=ss(q('e2',2)+1.9,q('e2',2)+3.0,t)*(1-ss(q('e3',1)-.15,q('e3',1)+.5,t));an_=1-ss(q('e3',2)-.1,q('e3',2)+1.2,t)
    ctx.disable(moderngl.BLEND);WALL(hsf,t=t,k=float(w*gs*.85),anti=float(an_),wl=float(wl));fb.use();ctx.enable(moderngl.BLEND);ctx.blend_func=(moderngl.ONE,moderngl.ONE);CP(fb,s=hs,k=1.);add();stars(.50*w,.9+t*.008)
    for i,(x,y,S,g_,inc,ro) in enumerate(GX):
        z=1+.006*(t-q('e1',0)+.1);galaxy(960+(x-960)*z,540+(y-540)*z,S,.78*w,g_,inc,ro,.02*t)
    lab('gamma rays',1010,120,w*wl,34,(1.,.72,.92),anc='l');lab('illustration: what a border would look like to gamma-ray eyes',960,1025,w*wl,28,(.72,.77,.86),'i')
    lab('no glow found',960,930,fin(t,q('e3',1),q('e3',2)+.2),36);lab('unless antimatter begins beyond nearly everything we can see',960,1025,fin(t,q('e3',2)+1.2,b-.1),28,(.72,.77,.86),'i')
# ==================================================================== 7. the rule is not quite even
NB=24
def s_bal(t):
    a=q('f1',0)-.15;b=q('f2',1)+.1;w=win(t,a,b,.7,.6)
    if w<=0:return
    s=q('f1',2)+2.2;u=float(ss(s,s+3.2,t));u=min(1,u+.05*np.sin((t-s)*2.2)*np.exp(-max(0,t-s-3)*1.2)*(t>s+1.5));x=np.clip(u,0,1)*(NB-1);i=min(int(x),NB-2);f=x-i;z=1.02+.006*(t-a)
    plate(f'bal_{i:02d}',1.2*w*(1-f),z);plate(f'bal_{i+1:02d}',1.2*w*f,z)
    k=fin(t,q('f1',1)+.4,q('f1',2)+.2);lab('1967',770,470,k,72,tW,'cb');lab('Andrei Sakharov',770,520,k,30,tW)
    k=fin(t,q('f1',2)+.9,b-.1);cm=960;lab('matter',430,860,k,32,tGO);lab('antimatter',1490,830,k,32,tBL)
QK=lambda t,R,sd=0:np.array([[np.cos(t*1.5+sd+i*2.09)*.9,np.sin(t*1.2+sd+i*2.09)*.8,np.sin(t*1.7+i*2.09)*.5] for i in range(3)])*R
def bary(cam,c,R,col,w,t,names,heavy=0.,sd=0,lk=1.):
    c=np.asarray(c,float);Q=c+QK(t,R*.44,sd);r=np.array([R*.17,R*.17,R*(.17+.17*heavy)]);cc=np.tile(np.asarray(col)*.9+.06,(3,1));cc[2]=cc[2]*(1-heavy)+np.array([.62,.16,.95])*heavy
    halo(cam,c,R*2,np.asarray(col)*.15*w);balls(cam,np.r_[Q,c[None]],np.r_[r,R],np.r_[cc,np.asarray(col)[None]],w,shell=np.r_[0,0,0,1.],emit=np.r_[.35,.35,.35,.12])
    if lk>0:
        xy,_=cam(Q)
        for p,n in zip(xy,names): lab(n,p[0],p[1]+10,w*lk,28,(1,1,1),'ib')
def s_crack(t):
    a=q('f2',1)-.1;b=q('f3',0)+.2;w=win(t,a,b,.6,.6)
    if w<=0:return
    stars(.35*w,t*.01);cam=Cam((0,0,15),(0,0,0),40);p1=1-ss(q('f2',2)-.5,q('f2',2)+.1,t);p2=1-p1
    if p1>0:
        # neutral kaon: a quark and an antiquark
        k=p1*w;c=np.array([0,.3,0]);R=1.5;th=t*1.6;Q=c+np.array([[np.cos(th),np.sin(th)*.7,.3*np.sin(th)],[-np.cos(th),-np.sin(th)*.7,-.3*np.sin(th)]])*.68;halo(cam,c,R*2,np.array([.7,.7,.8])*.13*k);balls(cam,np.r_[Q,c[None]],[.3,.3,R],np.array([GO,BL,[.72,.76,.88]]),k,shell=[0,0,1],emit=[.35,.35,.1]);lab('kaon',960,860,k*(1-ss(q('f2',2)-.5,q('f2',2)-.1,t)),40);lab('1964: James Cronin, Val Fitch and their team',960,912,k*ss(a+.5,a+1.1,t)*(1-ss(q('f2',2)-.5,q('f2',2)-.1,t)),30,(.72,.77,.86))
    if p2>0:
        k=p2*w;h=ss(q('f2',2)+3.0,q('f2',2)+4.0,t);bary(cam,(0,.3,0),1.5*(1+.22*h),GO,k,t,('u','d','b' if h>.5 else 'u'),h)
        lab('proton',960,875,k*ss(q('f2',2)+.1,q('f2',2)+.6,t)*(1-ss(q('f2',2)+2.8,q('f2',2)+3.3,t)),40);lab('its heavy cousin, the Λb',960,875,k*h,40);lab('2025: LHCb experiment, CERN',960,925,k*ss(q('f2',2)+3.4,q('f2',2)+4.,t),30,(.72,.77,.86))
# real Monte Carlo of the tally, using the measured asymmetry 2.45%
r7=np.random.default_rng(int(os.environ.get('SD',7)));MC=np.cumsum(r7.random(80000)<(1+.0245)/2)
tS=q('f3',0)+3.2;tE=q('f3',2)+.2
def s_tally(t):
    a=q('f3',0)-.1;b=q('g1',0)+.1;w=win(t,a,b,.6,.6)
    if w<=0:return
    stars(.3*w,t*.01);cam=Cam((0,-.9,15),(0,-.9,0),40);X=4.1
    per=.62
    for sg,col,nm in((-1,GO,('u','d','b')),(1,BL,('ū','d̄','b̄'))):
        c=np.array([sg*X,.75,0]);n=int(max(0,(t-tS)/per+(.5 if sg>0 else 0)));ph=((t-tS)/per+(.5 if sg>0 else 0))%1 if t>tS and t<tE+.6 else None
        if ph is None: bary(cam,c,1.05,col,w,t,('',)*3,1.,sg,0)
        else:
            if ph>.42: bary(cam,c,1.05*ss(.42,.7,ph),col,w,t,('',)*3,1.,sg,0)
            rr=np.random.default_rng(n*2+(sg>0));A=np.sort(rr.random(4)*.7+np.arange(4))*TAU/4;_o=A-np.pi/2;A=np.where(np.abs(_o)<.32,np.pi/2+np.where(_o<0,-.32,.32),A);d=np.stack([np.cos(A),np.sin(A),rr.normal(0,.3,4)],1);u=min(1.6,ph*2.0);P=c+d*(.3+3.0*u);kk=w*(1-ss(.55,1.,ph));pc,_=cam(P);p0,_=cam(c+d*.3)
            for j in range(4): line(np.linspace(p0[j],pc[j],12),np.asarray(col)*(np.linspace(0,.8,12)*kk)[:,None],2)
            balls(cam,P,[.24,.17,.13,.13],np.tile(np.asarray(col)*.8+.15,(4,1)),kk,emit=.3);ce,_=cam(c[None]);burst(ce,np.array([ph*per]),190,.8*w)
    pl,_=cam(np.array([[-X,0,0],[X,0,0]]));lab('Λb',pl[0,0],140,w,34,tGO);lab('anti-Λb',pl[1,0],140,w,34,tBL)
    N=int(np.clip(((t-tS)/(tE-tS)),0,1)**2.2*80000)
    f=.5 if N<1 else MC[N-1]/N;x0,x1,y=260.,1660.,850.;xm=x0+(x1-x0)*f;k=w*ss(tS-1.2,tS-.4,t)
    lin=lambda a_,b_,c_: fill(np.array([[a_,y-26],[b_,y-26]]),np.array([[a_,y+26],[b_,y+26]]),np.asarray(c_)*k,0.)
    lin(x0,xm-1,GO*.85);lin(xm+1,x1,BL*.95);line(np.array([[960,y-52],[960,y-32],[960,y+32],[960,y+52]]),np.ones(3)*k*.9,1.6);lab('50 : 50',960,y-66,k,24,tW)
    if N>0:
        s=f'{100*f:.1f}%';s2=f'{100-float(f"{100*f:.1f}"):.1f}%';lab(s,x0,y+92,k,54,tGO,'ib','l');lab(s2,x1,y+92,k,54,tBL,'ib','r');lab(f'{N:,} decays',960,y+92,k,28,tG)
    lab('replay using the measured difference, 2.45% ± 0.47%',960,1012,k*ss(tS,tS+.6,t),28,(.72,.77,.86),'i')
# ==================================================================== 8. not enough
FC=dict(P=(0,-3.4,1.9),G=(0,6,.15),lens=30)
FB_=np.array([((i+.5)*1.15,j*1.15,.012) for j in range(0,150) for i in range(-int(4+(j*1.15+3.4)*.66/1.15),int(4+(j*1.15+3.4)*.66/1.15)+1)]);r8=np.random.default_rng(2);F4=np.repeat(FB_,4,0);F4[:,:2]+=(r8.random((len(F4),2))-.5)*.36;fd=np.repeat(np.hypot(FB_[:,0],FB_[:,1]),4)
def s_field(t):
    a=q('g1',0)-.1;b=q('g2',0)+.1;w=win(t,a,b,.7,.6)
    if w<=0:return
    z=1.0+.022*(t-a);c=(.5,.5+.10*(1-1/z));plate('field',1.9*w,z,c);cam=BCam(FC['P'],FC['G'],FC['lens'],z,c)
    s=q('g1',1);k=ss(s+4.6,s+5.6,t)*(1-ss(q('g1',2)-.2,q('g1',2)+.2,t))*w;p,_=cam(np.array([[2.5*1.15,9*1.15,.02]]));dots(p,46,GO*k*(1.1+.2*np.sin(t*5)));dots(p,4.5,np.array([1.,.8,.5])*k*4,3);lab('1 grain',p[0,0],p[0,1]-50,k,28,tGO)
    lab('what the known laws would leave',960,110,fin(t,s+2.4,q('g1',2)-.05),32);lab('a rough estimate: short by a factor of billions',960,156,fin(t,s+2.9,q('g1',2)-.05),28,(.72,.77,.86),'i')
    g_=q('g1',2)
    if t>g_-.1:
        m=fd<(t-g_+.1)*42;xy,zz=cam(F4[m]);e=1.6*np.exp(-np.clip(t-g_+.1-fd[m]/42,0,9)*1.2)+1;dots(xy,np.clip(60/zz,2.6,16),GO*(w*e*np.clip(9/zz,.10,.8))[:,None]);dots(xy,np.clip(11/zz,.9,3.4),np.array([1.,.78,.45])*(w*e*np.clip(14/zz,.22,2.2))[:,None],3);lab('what we actually got',960,110,fin(t,g_+.5,b-.1),32,tGO)
# ==================================================================== 9. suspects
def clip(nm,t0,t,k,z=1.,c=(.5,.5)):
    if k<=.003:return
    i=int(np.clip((t-t0)*30,0,len(CL[nm])-1));f=CL[nm][i];key='clip_'+nm
    if key not in _cl: im=Image.open(f);tx=ctx.texture(im.size,3);tx.filter=(moderngl.LINEAR,)*2;_cl[key]=[tx,None]
    if _cl[key][1]!=i: _cl[key][0].write(Image.open(f).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM).tobytes());_cl[key][1]=i
    _im[key]=_cl[key][0];img(key,k,z,c)
import glob;import core;_im=core._im;_cl={};CL={n:sorted(glob.glob(f'clips/{n}/*.jpg')) for n in('earth','tank')}
def s_nu(t):
    a=q('g2',0)-.1;b=q('g3',0)+.1;w=win(t,a,b,.7,.6)
    if w<=0:return
    clip('earth',a,a+(t-a)*.74,w,1.02);lab('neutrinos',960,985,fin(t,q('g2',1)+.8,b-.1),36)
NH=46;r9=np.random.default_rng(17);HP=[]
while len(HP)<NH:
    p=(r9.random(3)*2-1)*np.array([10.5,5.2,5.])
    if abs(p[0])<3.4 and p[1]>2.6: continue
    if all(np.linalg.norm(p-x)>2.4 for x in HP): HP.append(p)
    elif r9.random()<.002: HP.append(p)
HP=np.array(HP);HT=q('g3',1)-.2+np.sort(r9.random(NH))*3.4;NCH=8;HM=np.zeros((NH,NCH),bool)
_s=np.r_[np.ones(NH*NCH//2+6),np.zeros(NH*NCH//2-6)].astype(bool);r9.shuffle(_s);HM=_s.reshape(NH,NCH);HD=r9.standard_normal((NH,NCH,3));HD/=np.linalg.norm(HD,axis=2,keepdims=True)
def s_heavy(t):
    a=q('g3',0)-.15;b=q('g4',0)+.1;w=win(t,a,b,.7,.6)
    if w<=0:return
    cam=Cam((1.2*np.sin(t*.14),.3,17),(0,0,0),42);fog(t,.13*w,np.array([.20,.10,.30])*.5,np.array([.8,.5,.75])*.7);gr=ss(q('g3',0)+.3,q('g3',0)+2.0,t);al=t<HT;P=HP+.12*np.stack([np.sin(t+HP[:,1]*9),np.cos(t*1.1+HP[:,0]*9),0*HP[:,0]],1);VI=np.array([.55,.40,.80])
    if gr>0: halo(cam,P[al],1.5*gr,VI*.12*w);balls(cam,P[al],.78*gr,VI,w,emit=.10,focus=17,ap=.12)
    ag=t-HT;m=ag>0
    if m.any():
        g_=ag[m];Q=P[m][:,None]+HD[m]*(2.3*(1-np.exp(-g_*1.3)))[:,None,None]+HD[m]*(.12*g_)[:,None,None];Q=Q.reshape(-1,3);cc=np.where(HM[m].reshape(-1)[:,None],GO,BL);halo(cam,Q,.34,cc*.22*w);balls(cam,Q,.14,cc,w,emit=.25,focus=17,ap=.12);xy,z=cam(P[m]);burst(xy,g_,1.8*cam.f/z,w)
        n=int(m.sum());nm=int(HM[m].sum());na=n*NCH-nm;k=w*ss(HT[0]+.5,HT[0]+1.2,t);lab(f'{nm}',880,130,k,60,tGO,'ib','r');lab(f'{na}',1040,130,k,60,tBL,'ib','l');lab(':',960,126,k,52,tW,'i')
    lab('heavy cousins of the neutrino',960,975,fin(t,q('g3',0)+2.4,b-.1),34);lab('one idea, not confirmed. The tilt is hugely exaggerated here',960,1018,fin(t,q('g3',1)+.8,b-.1),28,(.72,.77,.86),'i')
# two beams: chance of change for the hinted value, phys/nuosc.py
PN,PA_=.067,.033;NW_=300;r10=np.random.default_rng(6);BY=(r10.random((2,NW_))-.5)*150;BO=np.sort(r10.random((2,NW_)),1);BS=np.zeros((2,NW_),bool)
for i,p in enumerate((PN,PA_)): BS[i][r10.permutation(NW_)[:round(p*NW_)]]=True
def s_exp(t):
    a=q('g4',0)-.1;b=q('h1',0)+.05;w=win(t,a,b,.6,.7)
    if w<=0:return
    m=q('g4',2)+3.0;k1=1-ss(m-.4,m+.3,t);clip('tank',a,t,w*k1,1.02);lab('Super-Kamiokande, Japan',960,960,fin(t,q('g4',2)-.1,m-.4),36);lab('the detector at the end of the T2K beam',960,1008,fin(t,q('g4',2)+.4,m-.4),28,(.8,.84,.9),'i')
    k=ss(m-.3,m+.5,t)*w
    if k<=0:return
    stars(.25*k,t*.01);t0=m-1.0
    for i,(y,col,nm,tc) in enumerate(((370,GO,'neutrinos',tGO),(700,BL,'antineutrinos',tBL))):
        f=((t-t0)*.13+BO[i])%1;x=-60+f*2040;ch=BS[i]&(f>.40+.35*((BO[i]*77)%1));yy=y+BY[i]+4*np.sin(t*2+BO[i]*50);p=np.stack([x,yy],1);c=np.asarray(col)*k*.75*np.ones((NW_,3));line(np.stack([p-[34,0],p],1),np.stack([c*0,c*.7],1),1.4);dots(p[~ch],5,c[~ch]*1.5,3);pc=p[ch];dots(pc,34,np.array([.35,1.,.55])*k*.6);dots(pc,9,np.array([.55,1.,.70])*k*2.2,3);lab(nm,120,y-108,k,34,tc,anc='l')
    kk=k*ss(m+.6,m+1.3,t);dots(np.array([[1240,253]]),10,np.array([.55,1.,.70])*kk*2,3);lab('changed into another kind on the way',1262,262,kk,28,(.72,.77,.86),'i','l')
    h=q('g4',3);lab('about 7 in 100',1800,478,k*ss(h-.1,h+.5,t),34,(.70,1.,.80),'ib','r');lab('about 3 in 100',1800,808,k*ss(h+.2,h+.8,t),34,(.70,1.,.80),'ib','r')
    lab('what the hint from Japan would mean',960,905,k*ss(h+.3,h+.9,t)*(1-ss(q('g4',4)-.2,q('g4',4)+.2,t)),30);lab('not proof yet: bigger detectors are due around 2028 and 2031',960,905,k*ss(q('g4',4),q('g4',4)+.5,t),30)
# ==================================================================== 10. end
rE=np.random.default_rng(12);GE=[(rE.random()*1.1-.05,rE.random()*1.1-.05,10+60*rE.random()**4,rE.integers(0,3),rE.uniform(.2,1.4),rE.uniform(-1.5,1.5),rE.random()) for _ in range(120)]
def gals(t,k,z=1.,rv=1.):
    for x,y,S,g_,inc,ro,o in GE:
        kk=k*ss(o*.75,o*.75+.25,rv)
        if kk>.004: galaxy(960+(x-.5)*1920*z,540+(y-.5)*1080*z,S*z,kk*(.5+.5*S/60),int(g_),inc,ro,.3,n=int(300+S*S*1.2))
TE0=q('h2',0)-.05;TE1=q('h2',0,1)+.10
def s_end(t):
    a=q('h1',0)-.1;b=q('h2',0)+.05;w=win(t,a,b,.7,.6)
    if w>0:
        rv=ss(q('h1',2)-.2,q('h1',2)+1.7,t);gals(t,.95*w,1+.01*(t-a),rv)
        if rv>.02: stars(.4*w*rv,.2)
        k=(1-rv)*w;dots(np.array([[960,540]]),700,np.array([.30,.42,.75])*k*.045)
    a=q('h2',0)-.35;e=q('h2',1)-.05
    if a<t<e+.7:
        w=float(ss(a,a+.5,t)*(1-ss(e-.1,e+.5,t)));z=1.06+.01*(t-a);g=glow(t,TE0,TE1) if TE0<t<TE1+.6 else 0;level(lev(t,TE0,TE1),1.3*w*(1-.35*min(1,g)),z,fl=4.2*g*w);streams(t,boxcam(z),TE0,TE1,w)
    if t>e-.1:
        c=q('h2',1,1);k=float(ss(e-.05,e+.5,t));g=ss(c+1.2,c+4.6,t);z=1.02+.03*(t-e)+.5*g;plate('grains',1.25*k*(1-g),z);out=1-ss(DUR-1.5,DUR-.25,t);gals(t,.95*g*out,.82+.04*(t-c),g);stars(.4*g*out,.2)
def frame(t):
    begin()
    for f in(s_boxes,s_grains,s_twins,s_pair,s_soup,s_count,s_birth,s_light,s_box,s_else,s_wall,s_bal,s_crack,s_tally,s_field,s_nu,s_heavy,s_exp,s_end): f(t)
    finish(int(t*30),1.,float(ss(0,.8,t)*(1-ss(DUR-.8,DUR-.05,t))));flush()
