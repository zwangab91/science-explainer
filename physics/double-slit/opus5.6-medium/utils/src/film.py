import root
from core import *
import json,sys
C={k:(v[0],v[1]) for k,v in json.load(open('vo/cues.json'))['cues'].items()}
FPS=24;END=256.0
DISP='cormorant-garamond-latin-500-normal';ITAL='cormorant-garamond-latin-600-italic';SANS='inter-latin-500-normal';SANSR='inter-latin-400-normal'
WHT=(.95,.95,.93);DIM=(.72,.75,.78)
# ---------- physics data ----------
fx,fb=np.load('cache/flux_b_0.004.npy');fu=np.load('cache/flux_u_0.004.npy')[1];fl=fu[::-1]
def draw(pdf,n,seed,lim=14.6):
    p=np.where(abs(fx)<lim,np.clip(pdf,0,None),0);c=np.cumsum(p);c/=c[-1];r=np.random.default_rng(seed)
    return np.interp(r.random(n),c,fx),(lambda y:np.where(abs(y-6.1)>4.6,6.1+(y-6.1)*r.uniform(.3,.8,n),y))(6.1+1.75*r.standard_normal(n))
def bach(n,seed,vis=1.):   # Nebraska geometry: 62 nm slits, 272 nm apart, 50 pm; u = angle in units of lambda/d; central five orders shown
    u=np.linspace(-3.4,3.4,6001);p=np.sinc(62/272*u)**2*(1+vis*np.cos(2*np.pi*u));c=np.cumsum(p);c/=c[-1];r=np.random.default_rng(seed)
    return np.interp(r.random(n),c,u),np.clip(r.normal(0,.36,n),-1.02,1.02)
strip=1.91;sw=.35
PB=np.load('cache/psi_b.npy',mmap_mode='r');PU=np.load('cache/psi_u.npy',mmap_mode='r');REF=(np.asarray(PB[0],F)**2).sum(-1).max()
WA=np.load('cache/water.npy',mmap_mode='r');we=np.load('cache/water_e2.npy')
def psi(A,i):
    i=min(max(i,0),len(A)-1.001);a=int(i);d=(i-a)*.012;E=(2*np.pi/.5)**2/2
    c=lambda q:np.asarray(A[q],F).astype(F).view(np.complex64)[...,0]
    return c(a)*np.exp(-1j*E*d)*(1-(i-a))+c(a+1)*np.exp(1j*E*(.012-d))*(i-a)
def look(q,rip=1.):
    d=(q.real**2+q.imag**2)/REF;q_=d**.5;I=1.25*q_/(q_+.42);r=.5+.5*q.real/np.sqrt(q.real**2+q.imag**2+1e-9)
    return (I*(1-rip*.86+rip*1.25*r**1.6)).astype(F),I.astype(F)
DEEP=np.array([.02,.20,.27],F);MINT=np.array([.50,1.,.74],F);WINX=(1-sm((abs((np.arange(640)+.5)/16-20)-14.5)/5)).astype(F)[None]
def maps(mode,i,amt=1.,pre=1.):
    """mode: both / A (x>0 slit) / B / tag (paths marked, no interference)"""
    M=np.zeros((864,640,3),F);S=np.zeros((108,80,3),F)
    if mode=='both': L=[(psi(PB,i),MINT)]
    elif mode=='A': L=[(psi(PU,i),AMB)]
    elif mode=='B': L=[(psi(PU,i)[:,::-1],AZU)]
    else: q=psi(PU,i);L=[(q,AMB),(q[:,::-1],AZU)]
    for q,c in L:
        a,b=look(q);a=a*WINX;b=b*WINX
        cc=np.repeat(c[None],864,0).copy()
        if mode!='both': cc[:328]=MINT*(1/len(L))   # before the slits the wave is unmarked
        w=np.clip(a/1.3,0,1)[...,None]**.8;M+=a[...,None]*(cc[:,None]*w+(DEEP if mode=='both' else cc[:,None]*.45)*(1-w))*amt*.85;S+=cv2.resize(b,(80,108),interpolation=cv2.INTER_AREA)[...,None]*cc[::8][:,None]*amt
    M[:320]*=pre;S[:40]*=pre
    return M,S
Z0=np.zeros((2,2),F);ZM=np.zeros((2,2,3),F)
# ---------- screen textures ----------
def tex(): return np.zeros((TH,TW,3),F)
def put(T,x,y,age,col,r=.075,g=.75):
    k=TW/(2*SX);n=len(x)
    if n==0: return
    fl=np.exp(-np.maximum(age,0)/.16);c=np.asarray(col,F);c=np.broadcast_to(c,(n,3))
    splat(T,(np.asarray(x)+SX)*k,(SY1-np.asarray(y))*k,(r*k*(1+1.3*fl)).astype(float),(c*(g+2.6*fl)[:,None]).astype(F))
def bands(T,x,p,col,a):
    k=TW/(2*SX);q=np.interp((np.arange(TW)+.5)/k-SX,x,p/p[abs(x)<14].max());y=np.linspace(SY1,SY0,TH);T+=(np.exp(-((y-6.1)/3.3)**4)[:,None]*q)[...,None]*np.array(col,F)*a
def vline(T,x,col,a,w=.035): k=TW/(2*SX);xx=(np.arange(TW)+.5)/k-SX;T+=np.exp(-((xx-x)/w)**2)[None,:,None]*np.array(col,F)*a
def setf(W,H,cam,Tx=None,wat=0.,Wt=None,m=None,light=1.,key=1.,fill=1.,gA=0.,gB=0.,dA=99,dB=99,spp=4,seed=0,wall=True,screen=True,sheet=1.,vol=.055,cA=AMB,cB=AZU):
    B,mat=boxes(dA,dB,wall,screen);P=np.zeros(16);P[0]=light;P[1]=wat;P[2]=gA;P[3:6]=cA;P[6]=gB;P[7:10]=cB;P[10]=key*light;P[11]=fill*light;P[12]=1.
    if m is not None: P[13]=1;P[14]=vol;P[15]=sheet
    return trace(W,H,cam,B,mat,len(B),P,Tx if Tx is not None else tex(),Wt if Wt is not None else Z0,m[0] if m else ZM,m[1] if m else ZM,spp,seed)
lerp=lambda a,b,u:np.array(a,float)*(1-u)+np.array(b,float)*u
def cams(t,t0,t1,e0,e1,a0,a1,f0=35,f1=None,ease=True):
    u=np.clip((t-t0)/(t1-t0),0,1);u=float(sm(u)) if ease else u;return camera(lerp(e0,e1,u),lerp(a0,a1,u),f0+((f1 or f0)-f0)*u)
io=lambda t,a,b,f=.5:float(np.clip(min((t-a)/f,(b-t)/f),0,1))
# ---------- 2D phosphor close-up ----------
Bx,By=bach(9000,5)
def phos(W,H,u,v,age,sc,cx=0,cy=0,col=PHOS,r=.012,g=.8,base=.012):
    """u in fringe units; screen height units: v in +-1; sc = pixels(1080) per fringe unit"""
    k=H/1080;yy,xx=np.mgrid[0:H,0:W].astype(F);rng=np.random.default_rng(1);gr=cv2.resize(rng.random((H//2+1,W//2+1)).astype(F),(W,H))
    img=np.ones((H,W,3),F)*np.array([.5,.8,.75],F)*base*(.7+.6*gr[...,None])*np.exp(-(((xx/W-.5)*1.5)**2+((yy/H-.5)*1.5)**2))[...,None]
    if len(u):
        f=np.exp(-np.maximum(age,0)/.16);px=(W/2+(np.asarray(u)-cx)*sc*k);py=(H/2-(np.asarray(v)-cy)*sc*2.0*k)
        s=(px>-60)&(px<W+60);R=r*sc*k*(1+1.2*f)
        splat(img,px[s],py[s],np.maximum(R[s],.75),(np.broadcast_to(np.asarray(col,F),(len(u),3))*(g+2.4*f)[:,None])[s].astype(F))
    return img
def sched(pts):   # cumulative count N(t) -> arrival times
    t,n=np.array(pts,float).T;N=int(n[-1]);return np.interp(np.arange(1,N+1),n,t)
# ---------- arrival schedules ----------
h2=C['h2'][0];h3=C['h3'][0]
T_h=np.concatenate([[1.0,h2+.35,h2+1.25],np.sort(np.random.default_rng(2).uniform(h2+1.7,h3+.2,14)),h3+.2+7.6*(np.arange(6218)/6218)**(1/3.2)])
# ---------- shots ----------
def s_hook(t,W,H):
    n=int(np.searchsorted(T_h,t));u=float(sm(t,4.5,h3+5.5));z=np.exp(np.log(1500)*(1-u)+np.log(268)*u)
    cx=Bx[0]*(1-u);cy=By[0]*(1-u)-.02
    if t<5: cy=By[0]-.0
    img=phos(W,H,Bx[:n],By[:n],t-T_h[:n],z,cx,cy,r=.012+.012*u,g=.9-.45*u);k=float(sm(t,5.1,6.2))
    A=io(t,1.3,4.7,.7);it=[("The Double Slit",960,330,150,DISP,A,'mm',WHT),("one electron at a time",960,440,46,ITAL,A*.85,'mm',DIM)]
    if t>h3+.2: it.append((f"{n:,} electrons",1840,1010,30,SANS,.75*float(sm(t,h3+.2,h3+1)),'rs',DIM))
    return finish(grade(img,int(t*24)),it,W,H,float(sm(t,0,.6)))
hx,hy=draw(fb,5200,11);T_wide=np.concatenate([np.full(5000,-9.),C['h5'][0]-.2+np.arange(200)*.85])
def s_alone(t,W,H):   # wide: the machine, dots arriving singly
    a,b=C['h5'][0]-.35,C['a1'][0]-.3;n=int(np.searchsorted(T_wide,t));T=tex();put(T,hx[:n],hy[:n],t-T_wide[:n],PHOS,g=.34)
    c=cams(t,a,b+.5,(-3,7.2,8),(-13,14,-22),(0,6,34),(0,3.6,17),35)
    im,d=setf(W,H,c,T,light=.55+.0*t,seed=int(t*24));return finish(grade(im,int(t*24)),[],W,H,io(t,a-.5,b,.45))
def lab(c,W,H,p,s,a,dx=0,dy=-60,an='mm'):
    x,y,_,_=proj(c,p,W,H);k=1080/H;return (s,x*k+dx,y*k+dy,44,ITAL,a,an,WHT)
def s_setup(t,W,H):
    a,b=C['a1'][0]-.3,C['a2'][0]-.15;c=cams(t,a,b+1,(-15,9,-23),(-9,12,-25),(1,3.5,9),(0,4,14),36)
    w=float(sm(t,a+3.9,a+4.6));im,d=setf(W,H,c,light=1.1,seed=int(t*24))
    L=[lab(c,W,H,(0,6.4,-.5),"two narrow slits",io(t,a+2.1,b,.4),0,-70),lab(c,W,H,(0,11.8,34),"screen",io(t,a+4.6,b+.4,.4),0,-34)]
    return finish(grade(im,int(t*24)),L,W,H,float(sm(t,a,a+.5)))
# pellets: straight flights from a small distant source at z=-40
rp=np.random.default_rng(3);PT0=C['a2'][0]+1.2;NP=1900
pl=PT0+np.concatenate([[0,.45,.8,1.15],1.4+9.5*(np.arange(NP-4)/NP)**.62]);pxw=rp.uniform(-3.7,3.7,NP);pyw=rp.uniform(1.2,4.4,NP);pxw[:4]=[2.2,-2.1,.5,-2.3]
pok=abs(abs(pxw)-DX)<HW-.18;edge=(abs(abs(pxw)-DX)<HW-.05)&~pok;pok|=edge
pk=rp.normal(0,.012,NP)+edge*rp.normal(0,.05,NP);PV=46.;tw=pl+26/PV;ts=tw+34/PV
pxs=pxw*(74/40)+pk*34;pys=np.clip(pyw*1.55+rp.normal(0,.25,NP),1.2,10.8);OCH=np.array([.95,.50,.13],F)
def s_pellet(t,W,H):
    a,b=C['a2'][0]-.15,C['a4'][0]-.6;c=cams(t,a,b,(-10,13,-23),(-3,16,-17),(0,3,12),(0,3.2,15),37);T=tex()
    s=pok&(ts<t);put(T,pxs[s],pys[s],t-ts[s],OCH,r=.15,g=.55)
    im,d=setf(W,H,c,T,light=1.1,seed=int(t*24));pos=[];al=[]
    for sub in range(1):
        q=t;L=(pl<q);f=L&(q<np.where(pok,ts,tw));z=-26+(q-pl)*PV
        x=np.where(z<0,pxw*(z+40)/40,pxw+(pxs-pxw)*z/34);y=np.where(z<0,pyw,pyw+(pys-pyw)*z/34);pos.append(np.stack([x,y,z],1)[f])
        g=(~pok)&(tw<=q)&(q<tw+1.6);dtb=(q-tw)[g];z=-.72-dtb*9*(1-dtb*.25);y=np.maximum(.2,pyw[g]+2*dtb-14*dtb**2);x=pxw[g]*(1+.35*dtb);pos.append(np.stack([x,y,z],1))
    p=np.concatenate(pos);p=p[np.argsort(-p[:,2])].astype(float);balls(im,d,c,p,np.full(len(p),.2),np.broadcast_to(OCH*1.1,(len(p),3)).copy(),0,1.5)
    return finish(grade(im,int(t*24)),[],W,H)
WS=C['a4'][0]-.6
def s_water(t,W,H):
    q=(t-WS)*24+68.;N=len(WA)
    if q>N-30: q=N-30+((q-(N-30))%25)
    i=int(q);f=q-i;h=(np.asarray(WA[i],F)*(1-f)+np.asarray(WA[i+1],F)*f)*.115;h=np.tanh(h/.13)*.13
    a5,a6=C['a5'][0]-.4,C['a6'][0]-.3;T=tex();L=[];pins=[]
    if t<a5: c=cams(t,WS,a5,(-10,13,-17),(-4,17,-13),(0,1,10),(0,0,13),38)
    elif t<a6:
        c=cams(t,a5,a6,(-6,8.5,9),(-2,9.5,10),(-.8,.6,22.5),(-1.,.6,23),38)
        L=[lab(c,W,H,(-5.55,1.1,24),"crest meets crest",io(t,a5+1.0,a6-.2,.4),0,-100),lab(c,W,H,(2.8,1.1,24.5),"crest meets trough",io(t,a5+3.6,a6-.2,.4),0,-100)]
        pins=[((-5.55,1.1,24),io(t,a5+1,a6-.2,.4)),((2.8,1.1,24.5),io(t,a5+3.6,a6-.2,.4))]
    else:
        c=cams(t,a6,a6+6.5,(0,8.5,4),(0,9.5,-1),(0,4.4,34),(0,4.6,34),40);bands(T,we[0],we[1],(.25,.85,.95),.55*float(sm(t,a6+.3,a6+1.6)))
        z=[(-7.9,"strong",1.9),(-4.0,"calm",2.6),(0,"strong",3.1),(4.0,"calm",3.5)];L=[lab(c,W,H,(x,11.8,34),s,io(t,a6+q0,C['b1'][0]-.4,.3),0,-34) for x,s,q0 in z]
    im,d=setf(W,H,c,T,wat=1.,Wt=h,light=1.35,seed=int(t*24))
    for p,q in pins: X,Y,_,_=proj(c,p,W,H);splat(im,np.full(30,X),Y-np.linspace(4,74,30)*H/1080,np.full(30,1.1*H/1080),np.full((30,3),.5*q,F))
    return finish(grade(im,int(t*24)),L,W,H)
def s_onedot(t,W,H):
    a=C['b1'][0]-.3;n0=1400;ta=np.concatenate([np.full(n0,-9.),[a+3.35,a+5.2]]);n=int(np.searchsorted(ta,t));u=(t-a)/6
    im=phos(W,H,Bx[:n],By[:n],t-ta[:n],560+70*u,Bx[n0]*.8,By[n0]*.6,r=.016,g=.42+.0*u);return finish(grade(im,int(t*24)),[],W,H,float(sm(t,a,a+.4)))
rc=np.random.default_rng(9);NC=260;cph=rc.random(NC);cx0=rc.normal(0,1.6,NC);cy0=rc.normal(2.6,.8,NC);cf=rc.uniform(2,7,(NC,2));cp=rc.uniform(0,6.28,(NC,2));crank=rc.permutation(NC)
def s_crowd(t,W,H):   # the hypothesis: many at once, jostling; then the beam is thinned to one
    a,b=C['b2'][0]-.3,C['b3'][0]-.3;c=cams(t,a,b,(-12,8,-20),(-14,7,-14),(0,3,2),(0,3,4),36);im,d=setf(W,H,c,light=.6,seed=int(t*24))
    keep=max(1,int(NC*(1-float(sm(t,a+5.4,a+7.6)))));s=crank<keep;ph=(cph+(t-a)*.42)%1.;z=-24+ph*23.4
    x=cx0+.55*np.sin(cf[:,0]*t+cp[:,0])+.3*np.sin(2.3*cf[:,1]*t+cp[:,1]);y=cy0+.45*np.sin(cf[:,1]*t+cp[:,1])
    keep2=t>a+6.9
    if keep2: s=np.zeros(NC,bool)
    if keep2: s[0]=True;q_=((t-(a+6.9))/1.55)%1.;ph=ph*0+q_;z=z*0-13+12.3*q_;x=x*0+.35*np.sin(t*2);y=y*0+2.5
    X,Y,Z,K=proj(c,np.stack([x,y,z],1)[s],W,H);f=np.minimum(1,np.minimum(ph,1-ph)*12)[s];splat(im,X,Y,np.maximum(K*(.12 if keep2 else .085),1.),(np.outer(f,PHOS)*(3. if keep2 else 2.2)).astype(F))
    return finish(grade(im,int(t*24)),[],W,H,io(t,a-.5,b,.4))
_E={}
@nb.njit(fastmath=True,cache=True)
def globe(W,H,cam,D,Nt,sun,seed):
    img=np.zeros((H,W,3),np.float32);h,w=D.shape[:2]
    for i in range(H):
        for j in range(W):
            for s in range(2):
                X=(2*(j+.25+.5*s)/W-1)*cam[12]*W/H;Y=(1-2*(i+.25+.5*s)/H)*cam[12];d=cam[3:6]*X+cam[6:9]*Y+cam[9:12];d=d/math.sqrt((d*d).sum());o=cam[:3];b=(o*d).sum();q=b*b-(o*o).sum()+1;m2=(o*o).sum()-b*b
                if q>0 and b<0:
                    p=o+d*(-b-math.sqrt(q));u=(math.atan2(-p[0],p[2])/(2*math.pi)+.5)*w-.5;v=math.acos(min(1.,max(-1.,p[1])))/math.pi*h-.5
                    i0=min(h-2,max(0,int(v)));j0=int(u)%w;j1=(j0+1)%w;a=v-i0;e=u-int(u);l=(p*sun).sum();dl=max(0.,min(1.,l*1.5+.12));mu=-(d*p).sum()
                    for k in range(3):
                        c=(D[i0,j0,k]*(1-e)+D[i0,j1,k]*e)*(1-a)+(D[i0+1,j0,k]*(1-e)+D[i0+1,j1,k]*e)*a;n=(Nt[i0,j0,k]*(1-e)+Nt[i0,j1,k]*e)*(1-a)+(Nt[i0+1,j0,k]*(1-e)+Nt[i0+1,j1,k]*e)*a
                        img[i,j,k]+=(c*dl*.62+n*(1-dl)**2*1.3+(1-mu)**3*(.10,.24,.55)[k]*(dl+.25))/2
                elif b<0:
                    g=math.exp(-(math.sqrt(m2)-1)/.012)
                    for k in range(3): img[i,j,k]+=g*(.10,.26,.60)[k]*.45
    return img
def ll(la,lo): la,lo=np.radians(la),np.radians(lo);return np.stack([-np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],-1)
def s_earth(t,W,H):
    if not _E: _E['d'],_E['n']=[(cv2.imread(f'tex/{f}.jpg')[...,::-1].astype(F)/255)**2.2 for f in('earth-blue-marble','earth-night')]
    a,b=C['b3'][0]-.3,C['b4'][0]-.35;u=float(sm(t,a+2.5,a+9.5));mm=ll(3.849+9.,-156.966);e0=ll(27.,-104.);q=e0*(1-u)+mm*u;e=q/np.linalg.norm(q)*(1.52+2.5*u);P0=ll(40.82,-96.70);P1=ll(-36.692,147.998)
    c=camera(e,lerp(P0*.99,(0,0,0),u),40);sn=ll(12,-158);img=globe(W,H,c,_E['d'],_E['n'],sn/np.linalg.norm(sn),0)
    g=float(sm(t,a+6.3,a+9.4));w=np.arccos(P0@P1);s=np.linspace(0,1,400);arc=(np.sin((1-s)*w)[:,None]*P0+np.sin(s*w)[:,None]*P1)/np.sin(w)*1.004;n=int(400*g);k=H/1080
    if n>1: X,Y,_,_=proj(c,arc[:n],W,H);splat(img,X,Y,np.full(n,1.5*k),np.broadcast_to(PHOS*.40,(n,3)).copy())
    X0,Y0,_,_=proj(c,P0*1.003,W,H);pulse=np.exp(-((t-a-.8)%1.)/.2);splat(img,np.array([X0]),np.array([Y0]),np.array([(5+5*pulse)*k]),(PHOS*(1.2+2*pulse))[None].astype(F));L=[]
    L.append(("Lincoln, Nebraska: one landing",X0/k+26,Y0/k-24,32,SANSR,io(t,a+.9,b,.4),'ls',WHT))
    if g>.02:
        X,Y,_,_=proj(c,arc[max(n-1,0)],W,H);splat(img,np.array([X]),np.array([Y]),np.array([6*k]),(PHOS*2.4)[None].astype(F));L.append((f"next electron: about {int(round(14515*g,-2)):,} km behind",X/k-10,Y/k+58,32,SANSR,io(t,a+6.5,b,.4),'ms',WHT))
    L.append(("Bach, Pope, Liou & Batelaan, New Journal of Physics, 2013. Spacing from their electron speed and rate, drawn on a map for scale.",960,1040,24,SANSR,.7*io(t,a+.6,b,.4),'ms',DIM))
    return finish(grade(img,int(t*24),1.1),L,W,H,io(t,a,b,.4))
fc=[2,7,209,1004,6235]
def s_build(t,W,H):
    a,b=C['b4'][0]-.35,C['c1'][0]-.35;q=(t-a)/3.0;n=int(np.interp(q,[0,.12,.35,.6,1],fc)) if q<1 else 6235
    im=phos(W,H,Bx[2000:2000+n],By[2000:2000+n],np.full(n,9.),268+6*(t-a),0,-.02,r=.024,g=.46);m=int(min(1,n/6235)*120)
    return finish(grade(im,int(t*24)),[(f"{n:,} electrons",1840,1010,30,SANS,.75,'rs',DIM),(f"{m//60} h {m%60:02d} min",80,1010,30,SANS,.75,'ls',DIM)],W,H,io(t,a,b,.35))
# trap
c1,c2,c3,c4,c5=[C[k][0] for k in('c1','c2','c3','c4','c5')];NU=2600
ux,uy=draw(fu,NU,21);bx,by=draw(fb,2*NU,22);tu=c2-.35+3.9*(np.arange(NU)/NU);tb=c4-.55+3.2*(np.arange(2*NU)/(2*NU))
inS=lambda x:abs(x-strip)<sw
def s_trap(t,W,H):
    a,b=c1-.35,C['d1'][0]-.4;wipe1,wipe2=c2-.6,c4-.75;T=tex();cnt=[None,None]
    if t<wipe1: f=1-float(sm(t,wipe1-.4,wipe1));put(T,hx[:4200],hy[:4200],np.full(4200,9.),PHOS,g=.36*f)
    elif t<wipe2: n=int(np.searchsorted(tu,t));f=1-float(sm(t,wipe2-.4,wipe2));put(T,ux[:n],uy[:n],t-tu[:n],np.where(inS(ux[:n])[:,None],np.array([1.,.85,.35]),PHOS),g=.42*f,r=.06)
    else: n=int(np.searchsorted(tb,t));put(T,bx[:n],by[:n],t-tb[:n],np.where(inS(bx[:n])[:,None],np.array([1.,.85,.35]),PHOS),g=.36,r=.055)
    nu=int((inS(ux)&(tu<t)).sum());nb_=int((inS(bx)&(tb<t)).sum());k=float(sm(t,a+2.6,a+3.4))
    for s in(-1,1): vline(T,strip+s*(sw+.05),(1.,.80,.35),1.1*k)
    y=99
    d0,d1=c1+4.4,c1+5.4
    if t>d0: y=9.*(1-float(sm(t,d0,d1)))
    if t>c3+.2: y=9.*float(sm(t,c3+.2,c3+1.4))
    if t<d0-.9: y=99
    if t<d0: y=9.
    c6=C['c6'][0]
    c=cams(t,a,b,(-4.4,13.2,-15),(-2.4,13.0,-13),(1.4,4.6,14),(1.6,4.7,15),37)
    if t>c5-.2: u=float(sm(t,c5-.2,c5+4.6));c0=cams(c5-.2,a,b,(-4.4,13.2,-15),(-2.4,13.0,-13),(1.4,4.6,14),(1.6,4.7,15),37);e0=c0[:3];c=camera(lerp(e0,(4.5,9.5,7),u),lerp(lerp((1.4,4.6,14),(1.6,4.7,15),.55) if 0 else e0+c0[9:12]*29.,(3.2,5.6,34),u),37)
    if t>c6-.35: c=cams(t,c6-.35,b,(-7,5.2,-15),(-3.5,4.6,-12),(0,3.0,0),(0,3.2,4),34)
    im,d=setf(W,H,c,T,light=.95,dB=y,seed=int(t*24));L=[]
    A=io(t,wipe1+.3,c6-.3,.4);L.append(("simulation: landed in the marked band",1830,820,30,SANSR,A,'rs',DIM));L.append((f"one slit open   {nu}",1830,884,46,SANS,A,'rs',(1.,.86,.45)))
    if t>wipe2: L.append((f"both slits open   {nb_}",1830,950,46,SANS,io(t,wipe2+.3,c6-.3,.4),'rs',(1.,.86,.45)))
    return finish(grade(im,int(t*24)),L,W,H,io(t,a,b,.4))
# waves
d1,d2,d3,d4,d5,d6=[C[k][0] for k in('d1','d2','d3','d4','d5','d6')]
def route(im,c,W,H,p,a,col=(AMB,AZU),w=.05,g=1.):
    for s,cc in((1,col[0]),(-1,col[1])):
        q=np.linspace(0,1,900);A=np.array([0,YS+.05,-13.]);B=np.array([s*DX,YS+.05,0.]);D=np.array([p[0],YS+.05,34.]);P=np.concatenate([A+(B-A)*q[:260,None]/q[259],B+(D-B)*q[:640,None]/q[639]]);n=int(900*g);X,Y,_,K=proj(c,P[:n],W,H)
        if n: splat(im,X,Y,np.maximum(K*w,.8),np.broadcast_to(cc*a*.20,(n,3)).copy())
def s_wave1(t,W,H):
    a,b=d1-.4,d2-.45;i=np.interp(t,[a,d1+3.3,d1+5.6,b],[0,34,66,176]);m=maps('both',i,float(sm(t,d1+2.1,d1+4.)))
    c=cams(t,a,b,(-14,10,-20),(-8,19,-13),(0,1.5,-1),(0,0,10),37);T=tex();put(T,bx,by,np.full(2*NU,9.),PHOS,g=.10,r=.055);im,d=setf(W,H,c,T,m=m,light=.62,seed=int(t*24));x=0
    # the tiny ball that is NOT there
    k=float(sm(t,d1+.4,d1+1.)*(1-sm(t,d1+2.3,d1+3.2)))
    if k>0: X,Y,_,K=proj(c,(0,YS+.4,-12.5),W,H);splat(im,np.array([X]),np.array([Y]),np.array([K*.16]),(PHOS*2.4*k)[None].astype(F))
    return finish(grade(im,int(t*24)),[],W,H,float(sm(t,a,a+.5)))
def s_wave2(t,W,H):
    a,b=d2-.45,d3-.35;i=np.interp(t,[a,b],[205,262]);m=maps('both',i,1.05);c=cams(t,a,b,(-5,13,6),(-4,12.4,8),(.8,0,20.5),(.8,0,22),38)
    zc=-13+i*.012*4*np.pi;im,d=setf(W,H,c,m=m,light=.5,seed=int(t*24));g=zc/33.5
    L=[lab(c,W,H,(-3.78*g*.98,YS,zc),"add up",io(t,d2+.95,b,.3),0,-105),lab(c,W,H,(1.91*g,YS,zc),"cancel",io(t,d2+2.1,b,.3),0,-105)]
    L=[(q[0],q[1],q[2]-4,62)+q[4:] for q in L]
    k=1080/H
    for x,q in((-3.78*g*.98,L[0][5]),(1.91*g,L[1][5])):
        X,Y,_,_=proj(c,(x,YS,zc),W,H);n=30;splat(im,np.full(n,X),Y-np.linspace(18,78,n)/k,np.full(n,1.1/k),np.full((n,3),.5*q,F))
    return finish(grade(im,int(t*24)),L,W,H)
def s_wave3(t,W,H):
    a,b=d3-.35,d4-.45;i=np.interp(t,[a,b],[215,290]);c=cams(t,a,b,(-.01,55,13),(-.01,52,14),(0,0,14),(0,0,15),42);m=maps('both',i,1.);im,d=setf(W,H,c,m=m,light=.42,seed=int(t*24))
    route(im,c,W,H,(3.78,0,0),1.1*float(sm(t,d3+2.4,d3+3)),g=float(sm(t,d3+2.4,d3+5.2)));A=io(t,d3+4.0,b,.3)
    return finish(grade(im,int(t*24)),[lab(c,W,H,(DX+1.5,YS,12),"one route",A,40,0,'ls'),lab(c,W,H,(-DX-.6,YS,12),"the other route",A,-40,0,'rs')],W,H)
d5hit=C['d5'][0]+1.9;ex,ey=draw(fb,3600,33);ex[0]=3.7;ey[0]=6.6;ex[1:7]=[-.2,-7.6,.35,3.9,-3.6,.1]
T_e=np.concatenate([[d5hit],d6+.2+np.arange(6)*.42,d6+2.7+3.6*(np.arange(3593)/3593)**(1/2.2)])
def s_odds(t,W,H):
    a,b=d4-.45,C['e1'][0]-.35;T=tex();n=int(np.searchsorted(T_e,t))
    B=float(sm(t,d4+1.0,d4+3.2))*(1-float(sm(t,d5hit-.05,d5hit+.12)))+.45*float(sm(t,d6+.1,d6+1.))*(1-float(sm(t,d6+2.6,d6+4)))
    bands(T,fx,fb,MINT*.6,.6*B);put(T,ex[:n],ey[:n],t-T_e[:n],PHOS,g=.95-.5*min(1,n/900),r=.10-.025*min(1,n/600))
    i=np.interp(t,[a,d5hit],[240,335]);am=1.1*(1-float(sm(t,d5hit-.05,d5hit+.12)));m=maps('both',i,am) if am>0 else None
    c=cams(t,a,b,(-9,8.5,6),(-3.5,7.8,2),(.5,4.8,34),(0,5.4,34),38);im,d=setf(W,H,c,T,m=m,light=.55,seed=int(t*24))
    q=[(-3.78,"likely",d4+3.6),(1.91,"almost never",d4+6.2)];L=[lab(c,W,H,(x,11.8,34),s,io(t,t0,d5hit-.1,.3),0,-32) for x,s,t0 in q]
    return finish(grade(im,int(t*24)),L,W,H,io(t,a-.5,b,.35))
# which way
e1,e2,e3,e4,e5,e6,e7=[C[k][0] for k in('e1','e2','e3','e4','e5','e6','e7')]
def s_det(t,W,H):
    a,b=e1-.35,e2-.25;g=float(sm(t,e1+1.7,e1+2.5));c=cams(t,a,b,(-9,6.5,-15),(-6.5,6.5,-13),(0,2.9,0),(0,2.9,2),33);fl=1+.12*np.sin(t*31)*np.sin(t*17)
    im,d=setf(W,H,c,light=.72,gA=g*fl,gB=g*(2-fl),seed=int(t*24));return finish(grade(im,int(t*24)),[lab(c,W,H,(0,7,-.5),"a detector at each slit",io(t,e1+2.3,b,.4),0,-44)],W,H,float(sm(t,a,a+.4)))
def s_found(t,W,H):
    a,b=e2-.25,e3-.3;mid=(a+b)/2;w='A' if t<mid else 'B';q=t-(a if t<mid else mid);i=np.interp(q,[0,.75,b-mid],[56,88,215]);hitf=np.exp(-abs(q-.85)/.28) if q>.6 else 0
    m=maps(w,i,1.35,pre=1-float(sm(q,.8,.95)));c=cams(t,a,b,(-9,14,-14),(-7,16,-12),(0,1.,7),(0,1,8.5),37);k=.55*float(sm(q,.75,.85))
    im,d=setf(W,H,c,m=m,light=.55,gA=.35+(2.2*hitf+k if w=='A' else -.15*k),gB=.35+(2.2*hitf+k if w=='B' else -.15*k),seed=int(t*24))
    return finish(grade(im,int(t*24)),[],W,H)
NM=2600;mx,my=draw(fu,NM,41);side=np.random.default_rng(6).random(NM)<.5;mx=np.where(side,mx,-mx);mc=np.where(side[:,None],AMB,AZU);T_m=e3-.3+6.3*(np.arange(NM)/NM)**(1/1.4)
def s_gone(t,W,H):
    a,b=e3-.3,e5-.35;n=int(np.searchsorted(T_m,t));T=tex();put(T,mx[:n],my[:n],t-T_m[:n],mc[:n],g=.62)
    u=float(sm(t,e4-.3,e4+1.4));c=cams(t,a,b,(-4,9.6,-9),(-12,13,-27),(0,5.6,30),(0,4,14),35);im,d=setf(W,H,c,T,light=.62*(1-.72*u),gA=.7,gB=.7,seed=int(t*24))
    return finish(grade(im,int(t*24)),[("no one in the room",960,985,38,ITAL,io(t,e4+1.6,b,.3)*.9,'mm',WHT)],W,H,io(t,a-.5,b,.3))
def s_gentle(t,W,H):
    a,b=e5-.35,e6-.35;i=np.interp(t,[a,e5+3.2,e5+8.5,b],[40,95,205,242]);m=maps('tag',i,.95);c=cams(t,a,b,(-8,8,-14),(-1,25,-1),(0,1.6,2),(0,0,17),38)
    L=[("Dürr, Nonn & Rempe, Nature, 1998. Rubidium atoms, two paths, marked with microwaves.",960,1040,24,SANSR,.75*io(t,e5+2.6,b,.4),'ms',DIM),("two marked waves: they overlap, but they don't interfere",960,975,38,ITAL,.95*io(t,e5+9.2,b,.4),'mm',WHT)]
    im,d=setf(W,H,c,m=m,light=.5,gA=.6,gB=.6,seed=int(t*24));return finish(grade(im,int(t*24)),L,W,H,float(sm(t,a,a+.4)))
def s_trace(t,W,H):
    a,b=e6-.35,e6+4.9;i=np.interp(t,[a,b],[52,190]);am=1.;m=maps('A',i,1.25,pre=1.);c=cams(t,a,b,(6.8,4.2,11.5),(5.6,3.6,10),(1.4,2.4,-.5),(1.8,2.3,.5),33);im,d=setf(W,H,c,m=m,light=.5,screen=False,gA=.12,gB=0,seed=int(t*24))
    k=float(sm(t,a+1.6,a+2.3));X,Y,z,K=proj(c,(DX+.62,3.1,.62),W,H);tw=1+.15*np.sin(t*9);splat(im,np.array([X,X]),np.array([Y,Y]),np.array([K*.07,K*.32]),(np.stack([AMB*3.2,AMB*.45])*k*tw).astype(F))
    return finish(grade(im,int(t*24)),[lab(c,W,H,(DX+.62,3.1,.62),"a trace",io(t,a+2.3,b-.1,.4),40,-22,'ls')],W,H,float(sm(t,a,a+.35)))
# three strips: visibility = overlap of the two marker states
PN=[];
for q,v in enumerate((0.,.6,1.)):
    x,y=draw((fu+fl)*(1-v)+fb*v,1500,60+q);PN.append((x,y))
    # chance this electron used slit A given its position, only knowable to the degree the trace allows
def panel(img,W,H,T0,y0,h,x,y,t,cols,dur=1.5,x0=960,w=1500,ga=.62):
    k=H/1080;n=len(x);ta=T0+dur*(np.arange(n)/n)**(1/1.6);s=ta<t;px=(x0+x[s]/14.6*w/2)*k;py=(y0+(y[s]-6.1)/5.2*h/2)*k;f=np.exp(-(t-ta[s])/.16)
    img[int((y0-h/2-8)*k):int((y0+h/2+8)*k),int((x0-w/2-12)*k):int((x0+w/2+12)*k)]+=np.array([.010,.013,.015],F)
    splat(img,px,py,(3.1*k*(1+f)),(cols[s]*(ga+2*f)[:,None]).astype(F))
def s_fade(t,W,H):
    a,b=e6+4.9,C['f1'][0]-.4;im=np.zeros((H,W,3),F)+.003;ts=(a,e7-.1,e7+2.1);L=[];r=np.random.default_rng(3)
    for q,(v,name) in enumerate(((0.,"clear trace"),(.6,"faint trace"),(1.,"no trace"))):
        x,y=PN[q];pa=np.interp(x,fx,fu/(fu+fl+1e-9));D=np.sqrt(1-v*v);z=r.random(len(x))<pa;cc=np.where(z[:,None],AMB,AZU)*D+PHOS*.8*(1-D)
        if t>ts[q]: panel(im,W,H,ts[q],210+q*300,230,x,y,t,cc);L.append((name,110,210+q*300-140,34,ITAL,io(t,ts[q],b,.3),'lm',WHT))
    # labels sit above each strip
    L=[(s,212,y0+0,z,f,al,'lm',c) for s,x,y0,z,f,al,an,c in L];return finish(grade(im,int(t*24)),L,W,H,io(t,a,b,.35))
# sodium cluster: bcc lattice, 7000 atoms nearest the centre
g=np.arange(-14,15);G=np.stack(np.meshgrid(g,g,g),-1).reshape(-1,3).astype(float);G=np.concatenate([G,G+.5]);G=G[np.argsort((G**2).sum(1))][:7000]
def s_cluster(t,W,H):
    a,b=C['f1'][0]-.4,C['f2'][0]-.35;u=(t-a)/(b-a);th=.95+u*.9;R=np.array([[np.cos(th),0,np.sin(th)],[0,1,0],[-np.sin(th),0,np.cos(th)]]);tl=.35;R2=np.array([[1,0,0],[0,np.cos(tl),-np.sin(tl)],[0,np.sin(tl),np.cos(tl)]])
    p=G@R.T@R2.T*.429;rr=np.random.default_rng(int(t*24));c=camera((0,0,-33+8*float(sm(u))),(0,0,0),26);ds=np.linalg.norm(p,axis=1);s=ds>2.6;p=p[s];o=np.argsort(-p[:,2]);p=p[o]
    im=np.zeros((H,W,3),F)+np.array([.004,.006,.010],F);dep=np.full((H,W),1e9,F);bright=.35+.65*np.clip((np.linalg.norm(p,axis=1)-2.6)/1.4,0,1);balls(im,dep,c,p,np.full(len(p),.186),(np.array([.50,.56,.70])*bright[:,None]).astype(F),0,1.0)
    L=[("about 7,000 sodium atoms, 8 nanometers across",960,962,38,ITAL,.95*io(t,a+5.2,b,.5),'mm',WHT),("Pedalino et al., Nature, 2026. Three laser gratings instead of two slits. Structure illustrative.",960,1040,24,SANSR,.75*io(t,a+2,b,.4),'ms',DIM)]
    return finish(grade(im,int(t*24)),L,W,H,io(t,a,b,.45))
def s_what(t,W,H):
    a,b=C['f2'][0]-.35,C['g1'][0]-.4;i=np.interp(t,[a,b],[150,262]);m=maps('both',i,1.);c=cams(t,a,b,(7,4.6,30),(3,3.9,31),(0,1.2,8),(0,1.2,10),40);im,d=setf(W,H,c,m=m,light=.38,seed=int(t*24),screen=False)
    return finish(grade(im,int(t*24)),[],W,H,io(t,a,b,.45))
g1,g2,g3,g4=[C[k][0] for k in('g1','g2','g3','g4')]
def s_recap(t,W,H):
    a,b=g1-.4,g2-.35;c=cams(t,a,b,(-13,36,-8),(-9,38,-5),(0,0,15.5),(0,0,16),42);T=tex();hit_=g1+3.0;f=float(sm(t,g1+3.5,g1+4.2));put(T,ex[:1],ey[:1],np.array([t-hit_]) if t>hit_ else np.array([99.]),PHOS,r=.13,g=1.4 if t>hit_ else 0.)
    i=np.interp(t,[a,hit_],[90,325]);am=1.05*(1-float(sm(t,hit_-.05,hit_+.12)));im,d=setf(W,H,c,T,m=maps('both',i,am) if am>0 else None,light=.55,seed=int(t*24));route(im,c,W,H,(3.7,0,0),1.*f,g=float(sm(t,g1+3.5,g1+5.8)))
    return finish(grade(im,int(t*24)),[],W,H,io(t,a,b,.35))
def s_split(t,W,H):
    a,b=g2-.35,g3-.4;im=np.zeros((H,W,3),F)+.003;x,y=PN[2];panel(im,W,H,a,330,360,x,y,t,np.broadcast_to(PHOS,(1500,3)),1.7,ga=.6);L=[("both ways open",212,118,40,ITAL,io(t,a+.2,b,.3),'lm',WHT)];q=g2+2.6
    if t>q-.2: x,y=PN[0];z=np.random.default_rng(3).random(1500)<np.interp(x,fx,fu/(fu+fl+1e-9));panel(im,W,H,q,800,360,x,y,t,np.where(z[:,None],AMB,AZU),1.7);L.append(("a trace of the way it took",212,588,40,ITAL,io(t,q,b,.3),'lm',WHT))
    return finish(grade(im,int(t*24)),L,W,H,io(t,a,b,.3))
def s_end(t,W,H):
    a,b=g3-.4,252.2;hit_=g4+.1;n0=2600;T_=np.concatenate([[hit_],hit_+.5+3.2*(np.arange(n0)/n0)**(1/2.)]);n=int(np.searchsorted(T_,t));T=tex();put(T,ex[:n],ey[:n],t-T_[:n],PHOS,g=.95-.5*min(1,n/900),r=.10-.025*min(1,n/600))
    i=np.interp(t,[a,hit_],[62,330]);am=1.05*(1-float(sm(t,hit_-.05,hit_+.12)));c=cams(t,a,b,(0,12,-21),(0,11,-17.5),(0,4.4,14),(0,4.8,16),36);im,d=setf(W,H,c,T,m=maps('both',i,am) if am>0 else None,light=.6,seed=int(t*24))
    return finish(grade(im,int(t*24)),[],W,H,io(t,a,b,.6))
def s_card(t,W,H):
    a=252.2;A=io(t,a,END,.6);im=np.zeros((H,W,3),F)+.003
    R=["Electrons, one at a time: Merli, Missiroli & Pozzi, 1976 · Tonomura et al., 1989 · Bach et al., 2013","Marked paths: Dürr, Nonn & Rempe, Nature, 1998 · Clusters: Pedalino et al., Nature, 2026","Waves and dots computed from the Schrödinger equation. Slits, wavelength and distances not to scale."]
    return finish(grade(im,int(t*24)),[("The Double Slit",960,420,110,DISP,A,'mm',WHT)]+[(s,960,570+q*46,27,SANSR,A*.85,'mm',DIM) for q,s in enumerate(R)],W,H)
S=[(0,s_hook),(C['h5'][0]-.35,s_alone),(C['a1'][0]-.3,s_setup),(C['a2'][0]-.15,s_pellet),(WS,s_water),(C['b1'][0]-.3,s_onedot),(C['b2'][0]-.3,s_crowd),(C['b3'][0]-.3,s_earth),(C['b4'][0]-.35,s_build),(c1-.35,s_trap),(d1-.4,s_wave1),(d2-.45,s_wave2),(d3-.35,s_wave3),(d4-.45,s_odds),(e1-.35,s_det),(e2-.25,s_found),(e3-.3,s_gone),(e5-.35,s_gentle),(e6-.35,s_trace),(e6+4.9,s_fade),(C['f1'][0]-.4,s_cluster),(C['f2'][0]-.35,s_what),(g1-.4,s_recap),(g2-.35,s_split),(g3-.4,s_end),(252.2,s_card)]
def frame(t,W=1920,H=1080):
    f=[s for a,s in S if a<=t+1e-6][-1];return f(t,W,H)
