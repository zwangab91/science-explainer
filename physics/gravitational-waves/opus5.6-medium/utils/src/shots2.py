from shots1 import *
from eng import _xx,_yy
n_=1024
def grid(L,n=n_):
    g=np.linspace(-L,L,n,dtype=f32); return np.meshgrid(g,g)
# ---- E: two stars swing past each other; wave from the quadrupole formula, retarded ----
LE=60.0; XE,YE=grid(LE); RE=np.sqrt(XE*XE+YE*YE); PE=np.arctan2(YE,XE); CE,SE=np.cos(PE),np.sin(PE)
CS=3.3; TP=t0('b3')+3.1; FB=phys.Flyby(4.4,.68*CS,3.0,TP,math.radians(20)); QN=float(np.abs(FB.I).max())
_re=np.linspace(0,90,3000)
def shotE(t,fr):
    a=t0('b1')-.5; b=t0('c1')-.3; o=buf(); d=dbuf()
    I=FB.Idd(t-_re/CS); ia=lambda f:np.interp(RE.ravel(),_re,f).reshape(RE.shape).astype(f32)
    # in-plane observer: h+ = (Idd_phiphi - Idd_zz)/r ; positive = stretched along the plane, squeezed vertically
    w=(ia(I[0])*SE*SE+ia(I[1])*CE*CE-2*ia(I[2])*SE*CE)/QN; wave=w*ss(4,11,RE)*1.7/(1+RE/24)
    x,v=FB.rel(t); drop=6.0*float(ss(t0('b2')-.2,t0('b2')+1.6,t)); T=.95*wave; st=[]
    for m,sg in((FB.m1,FB.m2),(FB.m2,-FB.m1)):
        g=m/FB.m1; pos_=x*sg; tr=t-np.minimum(RE,85)/CS       # static bend follows the star, news of any swerve delayed by r/c
        xr,vr=FB.rel(tr.ravel()); q=(xr+vr*(np.minimum(RE,85)/CS).ravel()[:,None])*sg; q=q.reshape(n_,n_,2)
        T=T-drop*g/np.sqrt((XE-q[...,0])**2+(YE-q[...,1])**2+2.2**2); st.append((pos_,g))
    T=T.astype(f32); C=np.clip(wave*1.15,-.9,.9).astype(f32)
    k0=ss(t0('b1')+.6,t0('b2')+2.2,t); k1=ss(t0('b3')-1.4,t0('b3')+1.8,t); k2=ss(t0('b4')-.2,t0('b5')+.6,t); k3=ss(t0('b6')-.8,b,t); s1=st[0][0]
    pos=mixv(mixv(mixv((s1[0]-11.5+k0,s1[1]-7.5+k0,3.0+3.2*k0),(-19,-14,9.5),k1),(-13,-31,15),k2),(3,-39,19),k3)
    look=mixv(mixv(mixv((s1[0]+.8,s1[1]-1.3,.3-1.0*k0),(0,0,-.5),k1),(15,2,-1),k2),(10,2,-1),k3)
    c=Cam(pos,look,42); L=[]; S_=[]
    for p,g in st:
        z=-.55*drop*g/2.2+1.7*g**.33+.6; L.append([p[0],p[1],z+.3,1.7*g,1.1*g,.5*g,6.0]); q=c.proj([[p[0],p[1],z]])[0]; S_.append((q,g))
    fab_render(o,d,S,SB(),T,C,LE,float(T.min())-.01,float(T.max())+.01,c.arr(),np.array(L),3.0,95.,0.32)
    for q,g in sorted(S_,key=lambda s:-s[0][2]):
        if q[2]<1: continue
        r=c.k*1.35*g**.4/q[2]; co=(4.2,2.9,1.5) if g==1 else (3.0,3.0,3.3)
        glow(o,q[0],q[1],r*.95,co[0]*.36,co[1]*.25,co[2]*.17,1.5); orb(o,d,q[0],q[1],r,q[2]-3,0,*co,t*.02,NT)
    mx,my=34.0,4.0; i=int((mx/LE*.5+.5)*(n_-1)); j=int((my/LE*.5+.5)*(n_-1)); mz=float(T[j,i])
    m=c.proj([[mx,my,mz+1.0]])[0]; am=io(t,t0('b4')-.2,b,.8,.4)
    orb(o,d,m[0],m[1],c.k*.62/m[2],m[2]-1.5,2,.35*am+.02,.6*am+.02,1.0*am+.03,0,NT)
    y=post(o,fr,.65,1.0,io(t,a,b,.7,.35))
    text(y,'you',m[0],m[1]-c.k*.62/m[2]-30,34,am*.95,'Regular')
    hit=TP-1.0+math.hypot(mx,my)/CS
    text(y,'no change yet',m[0]+52,m[1]-c.k*.62/m[2]-30,30,am*io(t,t0('b4')+.9,hit,.4,.3)*.7,'Light',(.6,.75,1),'lm')
    text(y,'A flat picture of three-dimensional space. Not to scale.',W/2,Hh-58,27,io(t,t0('b1')+1,b,.6)*.7)
    return y
# ---- F/G: beads ----
def h_ring(t):
    a=t0('c3')+3.55; pk=[(a,0),(a+1.75,1),(a+3.45,-1),(a+5.0,1)]
    if t<a: return 0.0
    for (p,u),(q,v) in zip(pk,pk[1:]):
        if t<q: return u+(v-u)*(1-math.cos(math.pi*(t-p)/(q-p)))/2
    return math.cos(math.pi*(t-pk[-1][0])/1.55)
def exg(t):
    return 1-float(np.clip((t-t0('d1')-1.3)/2.0,0,1))
NB=26
def bead_ring(o,d,c,yy,h,rad,al,size=.052,items=None,base=(.62,.72,.95)):
    th=np.arange(NB)/NB*2*np.pi; P=np.stack([rad*np.cos(th)*(1-h/2),np.full(NB,yy),rad*np.sin(th)*(1+h/2)],-1)
    x=np.clip(h/.42,-1,1); col=np.array(base)*(1-.8*abs(x))+ (AMB if x>0 else CYA)*.8*abs(x)*1.2
    q=c.proj(P)
    for p in q:
        if p[2]>.3: items.append((p[2],p[0],p[1],c.k*size/p[2],col*al,al))
def flush(o,d,items,glo=.0):
    for z,x,y,r,col,al in sorted(items,key=lambda s:-s[0]):
        if al<.02: continue
        if al>.98: orb(o,d,x,y,r,z,2,*col.astype(float),0,NT)
        else:
            i0,i1=max(0,int(y-r*1.4-4)),min(Hh,int(y+r*1.4+5)); j0,j1=max(0,int(x-r*1.4-4)),min(W,int(x+r*1.4+5))
            if i1<=i0 or j1<=j0: continue
            sv=o[i0:i1,j0:j1].copy(); orb(o,d,x,y,r,z,2,*(col/max(al,.05)).astype(float),0,NT); o[i0:i1,j0:j1]=sv*(1-al)+o[i0:i1,j0:j1]*al
def ellipse(o,c,h,rad,y,col,a,w=1.4):
    th=np.linspace(0,2*np.pi,241); P=np.stack([rad*np.cos(th)*(1-h/2),0*th+y,rad*np.sin(th)*(1+h/2)],-1); poly(o,c.proj(P),w,np.array(col)*a)
def shotF(t,fr):
    a=t0('c1')-.3; b=t0('d2')-.3; o=buf(); d=dbuf()
    k=ss(t0('c3')-.9,t0('c3')+1.9,t)           # tunnel -> single ring
    pos=mixv((-4.4,-6.0,1.7),(0,-5.6,0),k); look=mixv((.3,1.8,0),(0,0,0),k); c=Cam(pos,look,38)
    sky_render(o,S,c.arr(),.22)
    items=[]; A=.42
    e=exg(t); H=A*h_ring(t)*10**(-20*(1-e))
    vis=1-k
    for i in range(15):
        yy=(i-7)*1.05
        env=ss(t0('c1')+.2,t0('c1')+1.4,t-(yy*-1+7.5)*0.0)
        front=12-(t-t0('c1')-.4)*4.0     # wave front moves toward camera (-y)
        hh=A*math.sin((yy-front)*1.15)*float(ss(front-.2,front+3.0,yy))
        if i==7: bead_ring(o,d,c,0,hh*(1-k)+H*k,1.2,1.0,items=items)
        elif vis>.02: bead_ring(o,d,c,yy,hh,1.2,float(vis),items=items)
        x=hh if i!=7 else hh*(1-k)+H*k
        sc=(AMB if x>0 else CYA)*abs(x)/A*.55+np.array(ICE)*.10
        ellipse(o,c,x,1.2,yy,sc,1.0 if i==7 else float(vis),1.2)
    flush(o,d,items)
    # reference circle + figure
    ref=float(ss(t0('c3')+1.7,t0('c3')+2.8,t))
    if ref>0:
        th=np.linspace(0,2*np.pi,121)
        P=c.proj(np.stack([1.2*np.cos(th),0*th,1.2*np.sin(th)],-1)); segs(o,P[:-1:2,:2],P[1::2,:2],np.full(60,1.0),np.tile(np.array([[.35,.42,.55]])*ref*.8,(60,1)))
    fg=float(ss(t0('c4')-.9,t0('c4')+.6,t))
    if fg>0: figure(o,c,(0,0,-.95),1.08,H,fg*1.0,.15,strain_col(H,A))
    # arrows
    ar=io(t,t0('c3')+3.4,t0('c4')-.2,.4,.8)
    if ar>0:
        x=H/A
        for s in(-1,1):
            for (dx,dz) in((0,s),(s,0)):
                g=x if dz else -x; col=(AMB if g>0 else CYA)*abs(g)*1.3*ar
                r0=1.2*(1+(H/2 if dz else -H/2))+.17; L=.30*abs(g); p0=np.array([dx*r0,0,dz*r0]); p1=np.array([dx*(r0+L),0,dz*(r0+L)])
                if g<0:p0,p1=p1,p0
                if L<.03: continue
                v=(p1-p0)/L; n=np.array([v[2],0,-v[0]]); hd=min(.09,L*.5)
                for u,w in((p0,p1),(p1,p1-hd*v+hd*.7*n),(p1,p1-hd*v-hd*.7*n)): poly(o,c.proj([u,w]),3.0,col)
    y=post(o,fr,.6,1.0,io(t,a,b,.4,.35))
    s=t0('c3')+3.55
    text(y,'taller, thinner',W/2+560,Hh/2,44,io(t,s+.7,s+2.45,.4,.35),'Light',AMB*.6+.4,'lm')
    text(y,'shorter, wider',W/2+640,Hh/2,44,io(t,s+2.7,s+4.2,.35,.35),'Light',CYA*.6+.4,'lm')
    m=io(t,t0('d1')+.5,b,.5,.35)
    if m>0:
        n=int(round(20*exg(t))); num=f'{4*10**n:,}'
        text(y,'stretch shown at',W/2,Hh-156,32,m*.75); text(y,'actual size' if n==0 else '×'+num,W/2,Hh-98,46,m,'Light',(1,1,1) if n==0 else AMB*.5+.5)
    return y
# ---- H: to the nearest star ----
def shotH(t,fr):
    a=t0('d2')-.3; b=t0('d3')+3.65; o=buf(); d=dbuf(); q=ss(a+.7,t1('d2')+.6,t); L=400.0
    q=q*q*(3-2*q); x=-6+q*(L-10)
    c=Cam((x,-7.0-14*math.sin(math.pi*q)**1,2.0+3*math.sin(math.pi*q)),(x+17+0*q,1.5,0),40); sky_render(o,S,c.arr(),.34)
    n=401; X=np.linspace(0,L,n); P=c.proj(np.stack([X,0*X,0*X],-1)); m=P[:,2]>.8; mm=m[:-1]&m[1:]
    zz=np.maximum(P[:-1,2],.8); segs(o,P[:-1,:2][mm],P[1:,:2][mm],np.clip(26/zz,.8,3)[mm],(np.array([[.5,.75,1.1]])*np.clip(26/zz,.1,1)[:,None])[mm])
    for X_ in range(0,401,5):
        p=c.proj([[X_,0,-.25 if X_%50 else -.6],[X_,0,.25 if X_%50 else .6]])
        if p[0,2]>.8: poly(o,p,min(2.,24/p[0,2]+.5),np.array([.4,.6,.9])*min(1,20/p[0,2]))
    for X_,col,r in((0,(4.2,2.9,1.6),1.25),(L,(3.6,1.25,.55),.62)):
        p=c.proj([[X_,0,0]])[0]
        if p[2]>1 and abs(p[0])<4000: 
            rr=c.k*r/p[2]; glow(o,p[0],p[1],rr*1.0,*[v*.35 for v in col],1.5); orb(o,d,p[0],p[1],rr,p[2],0,*col,t*.01,NT)
    y=post(o,fr,.65,1.0,io(t,a,b,.45,.3))
    km=q*40.2; A=io(t,a+.4,b,.4,.3)
    text(y,f'{km:,.1f} trillion km',W/2,Hh-110,54,A,'Light')
    p=c.proj([[0,0,1.9]])[0]; text(y,'Sun',p[0],p[1],34,A*(1 if p[2]>1 else 0),'Regular')
    p=c.proj([[L,0,1.15]])[0]; text(y,'Proxima Centauri',p[0],p[1]-10,34,A*float(ss(.93,1,q)),'Regular')
    return y
# ---- I: hair ----
@njit(parallel=True,fastmath=True)
def hair_r(out,N,cx,ang,R,zoom,sh,amt):
    H,W_=out.shape[0],out.shape[1]; ca=math.cos(ang);sa=math.sin(ang); n=N.shape[0]
    for j in prange(H):
        for i in range(W_):
            x=(i-W_/2-cx);y=(j-H/2); u=x*ca+y*sa; v=(-x*sa+y*ca)/(R*zoom)
            u/=R*zoom
            bg=0.010*math.exp(-(v*.35)**2)
            r=bg*.9;g=bg*1.0;b=bg*1.7
            cov=min(1.0,max(0.0,(1-abs(v))*R*zoom*.5+.5))
            if cov>0:
                vv=max(-1.0,min(1.0,v)); nz=math.sqrt(1-vv*vv); th=math.asin(vv)
                tx=N[int((th*70+400)%n),int((u*42+sh)%n)]; t2=N[int((th*150+100)%n),int((u*9+sh)%n)]
                e=u*2.3+0.20*math.sin(th*3.1+tx*.5)+.09*tx+.05*N[int((th*260+50)%n),int((u*20+sh)%n)]; f=e-math.floor(e)
                sc=(0.55+.45*f)*(1-0.75*math.exp(-(f/.055)**2)); eg=math.exp(-((f-.09)/.05)**2)
                dif=max(0.0,-.62*vv+.55*nz); rim=(1-nz)**2.6; sp=math.exp(-((vv+.42)/.10)**2)
                l=(.05+.42*dif)*sc*(1+.05*t2)
                rr=l*.40+rim*.85*(.6+.4*sc)+sp*(.20+.5*eg)*sc; gg=l*.20+rim*.50*(.6+.4*sc)+sp*(.17+.4*eg)*sc; bb=l*.10+rim*.30*(.6+.4*sc)+sp*(.14+.32*eg)*sc
                r=r*(1-cov)+rr*cov;g=g*(1-cov)+gg*cov;b=b*(1-cov)+bb*cov
            out[j,i,0]=r;out[j,i,1]=g;out[j,i,2]=b
def shotI(t,fr):
    a=t0('d3')+3.6; b=t0('d4')-.45; q=t-a; o=buf(); z=1+ .9*math.exp(-q*.9)*0+.05*q
    hair_r(o,NT,0,math.radians(-62),165,z,q*3,0)
    # bracket across hair
    A=float(ss(1.9,2.6,q))*1.0; an=math.radians(-62); nx,ny=-math.sin(an),math.cos(an); R=165*z; cx,cy=W/2,Hh/2
    y=post(o,fr,.6,1.0,io(t,a,b,.35,.35))
    text(y,'one human hair',W/2+330,Hh/2-30,46,io(t,a+1.6,b,.5,.35),'Light',(1,1,1),'lm')
    text(y,'the same proportion of 40 trillion km',W/2+330,Hh/2+36,34,io(t,a+2.2,b,.5,.35)*.75,'Light',(.8,.86,1),'lm')
    return y
# ---- J/L: two black holes ----
LS0=8.4   # final plunge: starting separation, scene units
TM=t1('e4e')+.95   # merger moment
def shotJ(t,fr):
    a=t0('d4')-.45; b=t0('e2')-.3; q=(t-a)/(b-a); o=buf()
    D=float(mixv(92,24,ss(0,1,q)**.8)); az=.6+.35*q
    c=Cam((-D*math.cos(az),-D*math.sin(az),D*.16),(0,0,0),36)
    B,_=pair(60-(t-a),60,7.2,.62,1.0)
    o=bh_frame(B,c,1.55,0,0)
    y=post(o,fr,.6,1.0,io(t,a,b,1.6,.3))
    text(y,'36 Suns     29 Suns',W/2,Hh-96,42,io(t,t0('e1')+1.6,b,.5,.3),'Light')
    return y
def shotL(t,fr):
    a=t0('e4a')-.15; b=TM+2.1; tau=TM-t
    az=.95+.03*(t-a); D=22-1.2*ss(a,TM,t)
    c=Cam((-D*math.cos(az),-D*math.sin(az),3.6),(0,0,0),36)
    B,_=pair(tau,TM-a,LS0,.5,.2); q=-tau
    gw=0.02*float(ss(-3.5,-.3,q)) if q<0 else .02+.09*float(ss(0,.12,q))*math.exp(-q/2.2)
    o=bh_frame(B,c,1.6,gw,t*7+3*ss(-3,0,q)*q)
    if q>-.02: o*=1+2.2*math.exp(-max(q,0)*6)
    return post(o,fr,.6,1.0,io(t,a,b,.15,.25))
# ---- K/M: inspiral on the fabric, to scale (1 scene unit = 3 M) ----
LK=62.0; XK,YK=grid(LK); RK=np.sqrt(XK*XK+YK*YK); TH=np.arctan2(YK,XK).astype(f32); UM=3.0
_rr=np.linspace(0,90,6000)
def fabK(t,c,tm,rate,gs=3.0,fog=100):
    """rate: M per second of film. Waves move at c = rate/UM scene units per second."""
    o=buf(); d=dbuf(); qr=(t-tm)*rate-_rr*UM; A=phys.amp(qr)*ss(1.2,5,_rr)/(1+_rr/22); ph=phys.phi(qr)
    ia=lambda f:np.interp(RK.ravel(),_rr,f).reshape(RK.shape).astype(f32)
    w=ia(A*np.cos(2*ph))*np.cos(2*TH)+ia(A*np.sin(2*ph))*np.sin(2*TH)   # = Idd_phiphi of a circular orbit, cos 2(phi-phase)
    q=(t-tm)*rate; s=float(phys.sep(-q)) if q<0 else 0; p=float(phys.phi(q)); T=1.1*w; C=np.clip(w*2.8,-1,1)
    if s>2: f1,f2=36/65,29/65; e=np.array([math.cos(p),math.sin(p)])*s/UM; B=[(*(e*f2),2*f1/UM),(*(-e*f1),2*f2/UM)]
    else: B=[(0,0,2*phys.Mf/UM)]
    for x,y_,r in B: T=T-1.5*r/.37/np.sqrt((XK-x)**2+(YK-y_)**2+.55)*.8
    T=T.astype(f32); fab_render(o,d,S,SB(),T,C.astype(f32),LK,float(T.min())-.01,float(T.max())+.01,c.arr(),np.array([[0,0,6,.05,.07,.1,8.]]),gs,fog,.30)
    for x,y_,r in sorted(B,key=lambda b:-((b[0]-c.p[0])**2+(b[1]-c.p[1])**2)):
        p=c.proj([[x,y_,-.35]])[0]; orb(o,d,p[0],p[1],c.k*r/p[2],p[2]-3,1,.40,.56,.85,0,NT)
    return o,d
def shotK(t,fr):
    a=t0('e2')-.3; b=t0('e4a')-.15; k=ss(a,b,t)
    c=Cam(mixv((-13,-8,5.0),(-6,-31,19),k),mixv((0,0,-.8),(0,1.5,-1),k),42)
    o,d=fabK(t,c,b+.9,110.)
    y=post(o,fr,.6,1.0,io(t,a,b,.35,.15)); text(y,'Orbits, ripples and speeds to scale, slowed 28 times. Ripple height exaggerated.',W/2,Hh-58,27,io(t,a+.8,b,.6)*.7); return y
_sr=np.random.default_rng(4); SP=_sr.standard_normal((9000,3)); SP/=np.linalg.norm(SP,axis=1)[:,None]; SU=_sr.random((9000,3))
def shotM(t,fr):
    a=TM+1.85; b=t0('e6')-.2; tm=a+1.6; q=t-a; k=ss(a,b,t)
    c=Cam(mixv((-14,-33,16),(-8,-40,23),k),(0,3,1.5),42)
    o,d=fabK(t,c,tm,30.,fog=110)
    ap=float(ss(t0('e5')+1.2,t0('e5')+2.0,t)); dz=t0('e5')+3.35; g=t-dz
    for i in range(3):
        X=np.array([(i-1)*4.6,0,8.2]); X=c.r*X[0]+np.array([0,0,X[2]]); p=c.proj([X])[0]; al=ap*(1-float(ss(0,.5,g)))
        if al>.01:
            r=c.k*1.35/p[2]*(.6+.4*ap)*(1+.25*float(ss(0,.5,g))); glow(o,p[0],p[1],r,1.3*al,.7*al,.28*al,1.5)
            sv=o.copy() if al<.99 else None; orb(o,dbuf(),p[0],p[1],r,1,0,4.2,2.9,1.5,t*.03+i*.3,NT)
            if sv is not None:o[:]=sv*(1-al)+o*al
        if g>0:
            n=3000; I=slice(i*n,(i+1)*n); P0=X+SP[I]*1.35*SU[I,0:1]**.33
            th=np.arctan2(SP[I,1],SP[I,0]); rr=1.0+g*(7.5+3*SU[I,1]); f=ss(0,1.0,g)
            tgt=np.stack([rr*np.cos(th),rr*np.sin(th),.6+0*th],-1); P=P0*(1-f)+tgt*f+SP[I]*.8*f*(1-f)
            pq=c.proj(P); pts(o,np.stack([pq[:,0],pq[:,1],c.k*.045/pq[:,2]],-1),np.tile(AMB*1.0*float(math.exp(-g*.9))*float(ss(0,.2,g)),(n,1)).astype(float))
    y=post(o,fr,.65,1.0,io(t,a,b,.35,.3))
    A=io(t,t0('e5')+1.5,b,.5,.3)
    text(y,'before: 65 Suns',W/2-260,Hh-110,40,A*float(ss(t0('e5')+.2,t0('e5')+.8,t)),'Light')
    text(y,'after: 62 Suns',W/2+260,Hh-110,40,io(t,dz,b,.5,.3),'Light',AMB*.6+.4)
    return y
# ---- N: outshines every star ----
def shotN(t,fr):
    a=t0('e6')-.2; b=t0('f1')-.35; q=t-a; o=buf(); o+=np.array([.0012,.002,.0045],f32)
    global_=t0('e6')+3.4; g=ss(global_-.3,t1('e6')-.1,t); g=g*g
    from shots1 import GT,gal_tex
    import shots1
    if shots1.GT is None: shots1.GT=gal_tex()
    d=GP[:,2]*.6+14; x=W/2+1500*GP[:,0]*1.0/d; y=Hh/2+1500*GP[:,1]/d; R=1500*GA[:,0]*1.0/d
    dl=np.clip(g*1.9-.9*GA[:,4]/1.3,0,1); dl=dl*dl*(3-2*dl); tx,ty=W/2+470,Hh/2
    sw=(1-dl)*dl*2.2; X=x*(1-dl)+tx*dl+sw*(y-ty)*.35; Y=y*(1-dl)+ty*dl-sw*(x-tx)*.35; RR=R*(1-dl*.93)
    P=np.stack([X,Y,RR,GA[:,1],np.cos(GA[:,2]),np.sin(GA[:,2]),GA[:,3],.8*GA[:,4]*(1-.75*dl),GA[:,5]],-1); spr(o,shots1.GT,P)
    fin=float(ss(.55,1,g)); r=62*fin
    if fin>0: glow(o,tx,ty,r*.8+1,.5*fin,.6*fin,.9*fin,1.5); orb(o,dbuf(),tx,ty,r,1,0,2.2,2.5,3.0,0,NT*0.4)
    # merger: flash then a steady disc with 12x the area
    mx=lerp(W/2,W/2-290,float(ss(global_-.5,global_+1.2,t))); fl=math.exp(-((q-.75)/.35)**2)
    grow=float(ss(.45,.9,q)); r2=62*math.sqrt(12)*grow
    o+= (fl*.9*np.exp(-(((_xx-mx)**2+(_yy-Hh/2)**2)/900**2))[...,None]*np.array([1.2,.85,.5],f32)).astype(f32)
    if grow>0:
        glow(o,mx,Hh/2,r2*.55,1.6*grow,.85*grow,.32*grow,1.6)
        orb(o,dbuf(),mx,Hh/2,r2,1,0,4.5,2.9,1.3,t*.01,NT*.5)
    if q>.6: o=rwarp(o,(q-.6)*900,170,26*math.exp(-(q-.6)*.8),mx,Hh/2,.5*math.exp(-(q-.6)*.9))
    y=post(o,fr,.7,1.0,io(t,a,b,.25,.35)); A=float(ss(t1('e6')-1.0,t1('e6')-.3,t))*(1-float(ss(b-.35,b,t)))
    text(y,'the collision',mx,Hh/2+305,38,A,'Light',AMB*.4+.6); text(y,'light of every star',tx,Hh/2+305,38,A,'Light')
    text(y,'power output, shown as area (published estimates range from 10 to 50 times)',W/2,Hh-70,30,A*.7)
    return y
