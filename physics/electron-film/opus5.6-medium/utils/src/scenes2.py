from scenes1 import *
from core import _pdf
# ---------------- D: notes / light ----------------
GAL=[((1,),1.,.06,99.0),((0,1),2.6,.0042,100.55),((0,0,1),4.4,.00075,101.9),((0,0,0,1),6.8,.00045,103.1)]
def packet(im,cam,xc,lam,col,a,amp=2.3,wid=4.6,t=0,sq=1.):
    if a<=0: return
    x=np.linspace(xc-3*wid,xc+3*wid,9000); e=np.exp(-((x-xc)/wid)**2)
    z=amp*sq*e*np.sin(2*np.pi*(x-xc)/lam); L=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(z)))])
    n=int(L[-1]/.016); x=np.interp(np.linspace(0,L[-1],n),L,x); e=np.exp(-((x-xc)/wid)**2); z=amp*sq*e*np.sin(2*np.pi*(x-xc)/lam)
    X,Y,Z=proj(np.stack([x,0*x,z],1),cam); b=(e**.8)[:,None]*np.asarray(col)*a
    splats(im,X.astype(np.float32),Y.astype(np.float32),np.full(n,2.2,np.float32),(b*.75).astype(np.float32))
    splats(im,X[::14].astype(np.float32),Y[::14].astype(np.float32),np.full(len(X[::14]),24,np.float32),(b[::14]*.13).astype(np.float32))
RED,GRN,UV=(1.,.10,.05),(.10,1.,.30),(.62,.28,1.)
def D(t):
    if t<104.5:
        k=sum(t>=g[3] for g in GAL)-1; k=max(k,0); im=black(); cam=camera(15,.5+(t-99)*.12,.22)
        for i,(co,sc,dr,t0) in enumerate(GAL):
            a=(ss(t0-.25,t0+.3,t) if i else ss(98.6,99.3,t))*(1-(ss(GAL[i+1][3]-.25,GAL[i+1][3]+.3,t) if i<3 else ss(104.1,104.5,t)))
            if a>0: im+=a*cloud(cam,co,(0,)*len(co),R=8.,scale=sc,dref=dr,gain=.34,seed=int(t*24)); PP=(S1,S2,S3,S4)[i]; pv=psi(PP,co); specks(im,cam,PP/sc,pv**2/_pdf(PP,2*i+3,(i+1)/2),np.where(pv[:,None]>0,CY,VI)*.6+.4*np.array([.6,.8,1.]),.30*a)
        proton(im,cam,.7*(1-ss(104.1,104.5,t)),.09)
        a=win(t,99.0,104.4,.5,.4); n=1+sum(ss(g[3]-.25,g[3]+.2,t) for g in GAL[1:])
        u=np.linspace(0,1,500); f0=int(math.floor(n));fr=n-f0
        s=(1-fr)*np.sin(np.pi*f0*u)+fr*np.sin(np.pi*(f0+1)*u); s=s*70*math.cos(t*15)
        y=H-130; P=np.stack([W/2-430+860*u,y-s],1); lines(im,P,CY,.9*a,2,10); 
        Pg=np.stack([W/2-430+860*u,y+s],1); lines(im,Pg,CY,.16*a,1,0)
        for q in(-430,430): glow(im,W/2+q,y,7,(1,1,1),.8*a,1*a)
        return im,lambda o:text(o,'Exact hydrogen shapes, each at its own zoom. Color shows the sign of the wave: crest or trough.',W/2,90,'sans',27,(.62,.72,.82),win(t,99.4,104.3,.5,.4))
    if t<126.6:
        cam=camera(15.5,.28+(t-104)*.018,.16)
        ab=ss(114.6,119.4,t); em=ss(124.3,125.3,t); th=(ab-em)*np.pi/2
        w=t*5.2
        im=cloud(cam,(math.cos(th),math.sin(th)),(0,-w-np.pi/2),R=9.4,scale=1.65,dref=.0085*lerp(2.2,1,math.sin(th)),gain=.24,seed=int(t*24))
        PP=np.concatenate([S1,S2]); pv=math.cos(th)*psi(PP,(1,))+math.sin(th)*psi(PP,(0,1))*np.exp(-1j*(w+np.pi/2)); f=.5+.5*pv.real/(np.abs(pv)+1e-12); specks(im,cam,PP/1.65,np.abs(pv)**2/(.5*_pdf(PP,3,.5)+.5*_pdf(PP,5,1.)),(f[:,None]*CY+(1-f[:,None])*VI)*.6+.4*np.array([.6,.8,1.]),.30*ss(104.4,105,t))
        im*=ss(104.4,105,t); proton(im,cam,.8,.12)
        packet(im,cam,-24+(t-104.5)*15,6.5,RED,1.*(t<109))
        packet(im,cam,-24+(t-107.9)*20,5.3,GRN,1.*(107.8<t<111))
        if 110<t<115.4:
            xc=min(0,-26+26*min(1,(t-110.6)/3.8)); q=ss(114.4,115.2,t); packet(im,cam,xc,1.2,UV,1.4*(1-q)+.9*q*(1-q),wid=lerp(4.6,.7,q),sq=1-q*.5)
        d=t-114.9
        if d>0: x,y,z=proj([[0,0,0]],cam); glow(im,x[0],y[0],200,UV,.55*math.exp(-d*2.2))
        d=t-124.9
        if d>0:
            glow(im,W/2,H/2,260,UV,.8*math.exp(-d*3),1.2*math.exp(-d*4)); packet(im,cam,2+d*19,1.2,UV,1.4*ss(0,.25,d),wid=lerp(1,4.6,ss(0,.5,d)))
        im*=1-ss(126.2,126.6,t)
        def ov(o):
            a=win(t,105,112,.5,.6); text(o,'Wavelengths in true proportion to each other, but not to the atom',W/2,90,'sans',27,(.62,.72,.82),a)
            text(o,'passes through',W/2,H-140,'ital',46,(1,.7,.65),win(t,106.2,107.8,.2,.4)); text(o,'passes through',W/2,H-140,'ital',46,(.7,1,.8),win(t,109.2,110.4,.2,.4))
            text(o,'ultraviolet, 121.6 nanometers',W/2,H-140,'ital',46,(.86,.78,1),win(t,111.8,114.5,.4,.4))
            text(o,'Slowed down about three million billion times',W/2,90,'sans',27,(.62,.72,.82),win(t,115.2,122.5,.5,.6))
            text(o,'two shapes at once',W/2,H-140,'ital',46,(.8,.93,1),win(t,116.2,118.8,.4,.4))
        return im,ov
    if t<129.6: return neon(t)
    return star(t)
def _open():
    m=np.zeros((H,W),np.uint8); y0,y1=390,690; T=18
    def pl(p): cv2.polylines(m,[np.array(p,np.int32)],False,255,T,cv2.LINE_AA)
    cv2.ellipse(m,(560,540),(105,150),0,0,360,255,T,cv2.LINE_AA)
    a=[(760+0,y1),(760,y0),(850,y0)]+[(850+75*math.sin(q),y0+80-80*math.cos(q)) for q in np.linspace(0,np.pi,24)]+[(778,y0+160)]; pl(a)
    pl([(1160,y0),(1010,y0),(1010,y1),(1160,y1)]); pl([(1030,540),(1130,540)])
    pl([(1260,y1),(1260,y0),(1430,y1),(1430,y0)]); return m.astype(np.float32)/255
def neon(t):
    if not hasattr(neon,'m'):
        m=_open(); g=[cv2.GaussianBlur(m,(0,0),s) for s in(4,22)]; big=cv2.resize(m,(W//8,H//8),interpolation=cv2.INTER_AREA)
        L=sum(w*cv2.resize(cv2.GaussianBlur(big,(0,0),s),(W,H)) for s,w in((6,1.6),(16,3.2),(34,4.)))
        # bricks
        bh,bw=64,190; r=np.floor(yy/bh); u=xx+(r%2)*bw/2; fx=np.minimum(u%bw,bw-u%bw);fy=np.minimum(yy%bh,bh-yy%bh)
        d=np.minimum(fx,fy); b=np.clip((d-4)/6,0,1); idx=(np.floor(u/bw)*7+r*13).astype(int)
        tone=.65+.5*np.random.default_rng(1).random(4000)[idx%4000]; n=np.random.default_rng(2).standard_normal((H//2,W//2)).astype(np.float32)
        n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.2),(W,H)); edge=np.clip(1-np.abs(d-7)/5,0,1)*np.where(yy%bh<bh/2,.5,-.3)
        neon.m,neon.g=m,g; neon.w=((b*tone+.18*(1-b))*(1+.7*n)+edge*.5).clip(.03)*L
        neon.core=cv2.erode(m,np.ones((7,7)))
        neon.core=cv2.GaussianBlur(neon.core,(0,0),2)
    d=t-126.6; on=ss(0,.12,d)*(0.25 if .16<d<.26 or .38<d<.44 else 1)
    im=neon.w[...,None]*np.array([.75,.13,.035],np.float32)*on*.55
    im+=(neon.g[0]*1.6+neon.g[1]*.8)[...,None]*np.array([1.,.16,.03],np.float32)*on; im+=neon.core[...,None]*np.array([1.3,.75,.45],np.float32)*on
    z=1+.03*d; im=cv2.warpAffine(im,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H)); im*=1-ss(129.3,129.6,t)
    return im,lambda o:text(o,'real neon glows orange-red: that is neon’s set of notes',W/2,H-110,'ital',42,(1,.88,.8),win(t,127.0,129.5,.3,.3))
def wl(l):
    l=np.asarray(l,np.float32); g=lambda m,a,b:np.exp(-.5*((l-m)/np.where(l<m,a,b))**2)
    X=1.056*g(599.8,37.9,31)+.362*g(442,16,26.7)-.065*g(501.1,20.4,26.2);Y=.821*g(568.8,46.9,40.5)+.286*g(530.9,16.3,31.1);Z=1.217*g(437,11.8,36)+.681*g(459,26,13.8)
    c=np.stack([3.24*X-1.54*Y-.5*Z,-.97*X+1.88*Y+.04*Z,.056*X-.2*Y+1.06*Z],-1); return np.clip(c,0,None)
@njit(fastmath=True,cache=True)
def sun(w,h,cx,cy,R,t):
    o=np.zeros((h,w,3),np.float32)
    for j in range(h):
        for i in range(w):
            x=(i-cx)/R;y=(j-cy)/R;r=math.sqrt(x*x+y*y)
            if r<1:
                z=math.sqrt(1-r*r);u=x/(z+.45);v=y/(z+.45)
                a,b,q=voro(u*95+1.2*fbm(u*40,v*40+t*.2,3,3),v*95+t*.12,9)
                g=(.80+.28*min(1.,(b-a)*2.))*(.35+1.35*fbm(u*7+t*.03,v*7,21,5))
                l=(.32+.68*z)*g; o[j,i,0]=l*1.55;o[j,i,1]=l*l*.78+.12*l;o[j,i,2]=l*l*l*.28
            else:
                q=math.exp(-(r-1)*9)*.55+math.exp(-(r-1)*2.2)*.12; o[j,i,0]=q;o[j,i,1]=q*.42;o[j,i,2]=q*.12
    return o
def star(t):
    im=up(sun(960,540,90.,300.,330.,t)); a=ss(130.0,131.0,t); x0,x1,y0,y1=880,1800,400,640
    u=np.arange(x1-x0)/(x1-x0); l=395+u*(690-395); c=wl(l); c=c/c.max(); c=.62*c/(.35+c)*1.1+.015
    for L in(656.3,486.1,434.0,410.2): c*=(1-.96*ss(131.0,131.7,t)*np.exp(-((l-L)/1.5)**2))[:,None]
    n=int((x1-x0)*a)
    if n>2: im[y0:y1,x0:x0+n]=im[y0:y1,x0:x0+n]*.1+c[:n][None]*np.minimum(1,np.minimum(np.arange(y1-y0),np.arange(y1-y0)[::-1])/6)[:,None,None]
    im*=ss(129.6,130,t)*(1-ss(133.8,134.3,t))
    def ov(o):
        k=win(t,131.2,133.9,.4,.4)
        text(o,'missing notes: hydrogen',(x0+x1)/2,y1+96,'ital',46,(1,1,1),k); text(o,'Sun: illustration. Lines at 410, 434, 486 and 656 nanometers, widths exaggerated.',(x0+x1)/2,y1+160,'sans',24,(.75,.72,.68),k)
        for L in(656.3,486.1,434.0,410.2):
            x=int(x0+(L-395)/295*(x1-x0)); r=o[y1+12:y1+42,x-1:x+1]; r*=1-k; r+=k*.9
    return im,ov
# ---------------- E: double slit ----------------
TD=np.load('cache/tdse.npy',mmap_mode='r'); GX0,GY0,GD,XS=np.load('cache/xy.npy')
PK=None
@njit(fastmath=True,cache=True)
def sheet(w,h,cp,f,r,u,foc,re,ims,gx,gy,gd,gn,amb,det,scr,xs,panel):
    o=np.zeros((h,w,3),np.float32);nh,nw=re.shape;HM=5.
    for j in range(h):
        for i in range(w):
            a=(i+.5-w/2)/(w/2)/foc;b=-(j+.5-h/2)/(w/2)/foc
            dx=f[0]+a*r[0]+b*u[0];dy=f[1]+a*r[1]+b*u[1];dz=f[2]+a*r[2]+b*u[2]
            n=1/math.sqrt(dx*dx+dy*dy+dz*dz);dx*=n;dy*=n;dz*=n
            tw=1e9;cr=cg=cb=0.;hitw=False
            # wall boxes
            for q in range(3):
                y0,y1=((-200.,-10.2),(-5.8,5.8),(10.2,200.))[q];z1=13.
                ta=-1e9;tb=1e9
                for (p,d,lo,hi) in((cp[0],dx,-.7,.7),(cp[1],dy,y0,y1),(cp[2],dz,-1.,z1)):
                    if abs(d)<1e-9:
                        if p<lo or p>hi: ta=1e9
                        continue
                    t1=(lo-p)/d;t2=(hi-p)/d
                    if t1>t2: t1,t2=t2,t1
                    ta=max(ta,t1);tb=min(tb,t2)
                if ta<tb and ta>0 and ta<tw:
                    tw=ta;hitw=True;x=cp[0]+dx*ta;y=cp[1]+dy*ta;z=cp[2]+dz*ta
                    e=min(abs(z-z1),min(abs(y-y0),abs(y-y1)));top=1. if abs(z-z1)<.02 else 0.
                    fall=math.exp(-abs(y)/38)
                    s=(.018+.05*top)*(.35+fall)+.5*math.exp(-e*3.2)*fall*.55
                    cr=s*.5;cg=s*.75;cb=s*1.05
                    g=math.exp(-((abs(y)-8)**2/9.+((z-3)**2)/20.))*det
                    cr+=g*1.6;cg+=g*.75;cb+=g*.15
            ts=1e9
            if dx>1e-6:
                t1=(xs-cp[0])/dx;y=cp[1]+dy*t1;z=cp[2]+dz*t1
                if t1>0 and abs(y)<84 and 0<z<48: ts=t1
            # wave sheet
            if dz<0:
                ta=max(0.,(HM-cp[2])/dz);tb=-cp[2]/dz
                tend=min(tb,tw,ts);S=40;st=(tb-ta)/S;tt=ta;ph=0.;pz=0.;A=0.;c=0.;ok=False
                for k in range(S+1):
                    x=cp[0]+dx*tt;y=cp[1]+dy*tt;z=cp[2]+dz*tt
                    gxi=(x-gx)/gd;gyi=(y-gy)/gd
                    if 1<gxi<nw-2 and 1<gyi<nh-2 and x<xs:
                        i0=int(gxi);j0=int(gyi);fx=gxi-i0;fy=gyi-j0
                        R=(re[j0,i0]*(1-fx)+re[j0,i0+1]*fx)*(1-fy)+(re[j0+1,i0]*(1-fx)+re[j0+1,i0+1]*fx)*fy
                        I=(ims[j0,i0]*(1-fx)+ims[j0,i0+1]*fx)*(1-fy)+(ims[j0+1,i0]*(1-fx)+ims[j0+1,i0+1]*fx)*fy
                        A=math.sqrt(R*R+I*I)*gn;c=R*gn/(A+1e-9)
                        Ac=A/(1+.35*A)
                        hh=Ac*(1.5+1.1*c)
                        if z<=hh:
                            ok=True
                            if k>0: tt-=st*min(1.,max(0.,(hh-z)/((hh-z)+(pz-ph)+1e-9)))
                            break
                        pz=z;ph=hh
                    else: A=0.
                    tt+=st
                if tt<tend+st and tb>0:
                    fade=1. if tt<=tend+.5 else 0.
                    x=cp[0]+dx*tb;y=cp[1]+dy*tb
                    if ok and fade>0:
                        if cp[0]+dx*tt<.7: c=c*amb
                        Ac=A/(1+.35*A);m=(.5+.5*c);cs=m*m*m
                        cr+=0 if hitw and tt>tw else Ac*(.10+.75*cs*.55+.22*(1-m));cg+=0 if hitw and tt>tw else Ac*(.10+1.0*cs+.03*(1-m));cb+=0 if hitw and tt>tw else Ac*(.30+1.25*cs+.45*(1-m))
                    if tb<min(tw,ts):
                        d=math.exp(-math.sqrt((x-10)**2+y*y)/95.);cr+=.010*d;cg+=.018*d;cb+=.034*d
            if ts<tw and ts<1e8:
                y=cp[1]+dy*ts;z=cp[2]+dz*ts;e=min(84-abs(y),min(z,48-z))
                g=.022*panel+.20*panel*math.exp(-e*1.6);cr+=g*.5;cg+=g*.8;cb+=g*1.1
            o[j,i,0]=cr;o[j,i,1]=cg;o[j,i,2]=cb
    return o
def _dist():
    b=np.load('cache/flux_b_0.04.npy');U=np.load('cache/flux_u_0.04.npy')[1]+np.load('cache/flux_l_0.04.npy')[1]; y=b[0]
    from scipy.ndimage import gaussian_filter1d as gf
    r=np.random.default_rng(12); out=[]
    for d in(b[1],U):
        p=np.clip(d,0,None);p[np.abs(y)>80]=0;c=np.cumsum(p);c/=c[-1]
        out.append(np.stack([np.interp(r.random(14000),c,y)+r.uniform(-.12,.12,14000),24+8.5*2.6*np.tanh(r.standard_normal(14000)/2.2)],1))
    out[0][0]=(17.9,25.); return out
DOTS=_dist()
SF=PI([133.9,136,139.5,141.2,143.2,146.5,150.4,152.9,154],[0,12,40,54,64,112,176,232,250])
E_C=PI([134,139,142,145,149,152,153.8,157,163,167.5,169,174],np.array([[-125,-14,30],[-78,-6,30],[-50,10,30],[-34,24,40],[0,30,52],[30,10,44],[42,2,30],[38,0,26],[26,3,26],[24,0,26],[-108,-24,60],[-114,-34,60]],float))
E_L=PI([134,139,142,145,149,152,153.8,157,163,167.5,169,174],np.array([[-10,0,0],[4,0,2],[14,0,2],[30,0,0],[58,0,0],[100,0,12],[108,0,22],[108,0,23],[108,0,23],[108,0,23],[108,0,0],[108,0,0]],float))
def Ex(t):
    c=E_C(t);cam=look(c,E_L(t),1.45); f=float(np.clip(SF(min(t,154)),0,258)); i=int(f);q=f-i
    a=np.asarray(TD[i],np.float32);b=np.asarray(TD[i+1],np.float32)
    R0,I0,R1,I1=a[:,0::2],a[:,1::2],b[:,0::2],b[:,1::2]
    # interpolate amplitude and phase between stored steps
    A=(1-q)*np.hypot(R0,I0)+q*np.hypot(R1,I1); d=np.arctan2(R0*I1-I0*R1,R0*R1+I0*I1); p=np.arctan2(I0,R0)+q*d
    gn=float(np.exp(np.interp(f,[0,45,75,120,235],np.log([42,46,130,235,320]))))
    gn*=1-ss(153.0,153.25,t)
    yc=np.arange(A.shape[1])*GD+GX0
    back=1-ss(50,75,f)*.8; A=A*np.where(yc<0,back*np.clip((yc-GX0)/20,0,1),1)[None].astype(np.float32)
    hit=153.15
    det=ss(168.3,169.3,t)*(.8+.2*math.sin(t*5))
    im=up(sheet(1440,810,cam[0],cam[1],cam[2],cam[3],cam[4],(A*np.cos(p)).astype(np.float32),(A*np.sin(p)).astype(np.float32),GX0,GY0,GD,gn,1-.8*ss(30,44,f),det,0.,XS,ss(146,150,t)))
    if t>hit:
        if t<155.6: n=1
        else: n=int(1+13900*(ss(155.4,165.5,t)**1.0*((t-155.4)/10.1 if t<165.5 else 1)**2.6))
        flip=ss(168.6,171.2,t)
        for k,(D_,w) in enumerate(((DOTS[0],1-flip),(DOTS[1],flip))):
            if w<=0: continue
            m=n if k==0 else 14000; P=np.stack([np.full(m,XS-.1),D_[:m,0],D_[:m,1]],1); sel=np.arange(m)/m
            X,Y,Z=proj(P,cam); s=np.clip(.26/Z*cam[4]*W/2,1.0,9)
            br=.95*lerp(1.5,.62,ss(200,5000,m))*(1. if k==0 else 1)
            # dots switch over one by one
            if 0<flip<1: vis=(np.random.default_rng(3+k).random(m)<w)
            else: vis=np.ones(m,bool)
            ok=vis&(Z>0); C_=np.tile(np.array([[.45,.88,1.]])*br,(m,1))
            if k==0 and n<13000 and n>1:
                fresh=max(1,int(n*.03)); C_[n-fresh:n]*=2.2
            splats(im,X[ok].astype(np.float32),Y[ok].astype(np.float32),s[ok].astype(np.float32),C_[ok].astype(np.float32))
        d=t-hit; X,Y,Z=proj([[XS,17.9,25.]],cam); g=math.exp(-d*1.6)
        glow(im,X[0],Y[0],46,CY,2.0*g,3*g); glow(im,X[0],Y[0],13,CY,1.4*(1-ss(156,158,t)),1.5*(1-ss(156,158,t)))
    if det>0:
        for q in(-8,8):
            X,Y,Z=proj([[0,q,4.]],cam); glow(im,X[0],Y[0],60,OR,.55*det); glow(im,X[0],Y[0],14,OR,.8*det,.9*det)
    im*=ss(134.2,135.0,t)*(1-ss(173.0,173.5,t))
    def ov(o):
        text(o,'Solved from the Schrödinger equation, scaled down. Brightness raised as the wave spreads.',W/2,90,'sans',27,(.62,.72,.82),win(t,144.0,148.5,.6,.6))
        text(o,'one electron, one dot',W/2,H-120,'ital',46,(.8,.93,1),win(t,153.9,155.7,.3,.3))
        text(o,'Done with real electrons, one at a time: Tonomura 1989, Bach 2013',W/2,90,'sans',27,(.62,.72,.82),win(t,159.5,164.6,.6,.6))
        text(o,'checked at the openings',W/2,H-120,'ital',46,(1,.85,.65),win(t,169.6,173.2,.4,.4))
    return im,ov
# ---------------- F: Pauli ----------------
def S_(R): return np.exp(-R)*(1+R+R*R/3)
_tr=np.load('cache/trip.npy'); _tp=PI(_tr[0],_tr[1])
def Etrip(R): return np.where(np.asarray(R)>8,0.,_tp(np.minimum(R,8.)))      # exact two-electron energy (hartree), checked against Kolos & Wolniewicz 1965
_BP=[]
def twin(im,cam,s,x1,k,seed,cA,cB,gain=.30):
    '''cloud of your twin, given that you were found at x1 on the axis; k=0: both plain clouds'''
    a=math.exp(-abs(x1+s));b=math.exp(-abs(x1-s)); n=math.sqrt(a*a+b*b-2*a*b*S_(2*s)); a/=n;b/=n
    o=black()
    if k<1: o+=(1-k)*cloud(cam,mode=2,sep=s,R=5.2+s,seed=seed,gain=gain,colA=cA,colB=cB)
    if k>0: o+=k*cloud(cam,(a,b),(0,0),mode=1,sep=s,R=5.2+s,seed=seed,gain=gain,colA=cA,colB=cB)
    PA=S1-[s,0,0];PB=S1+[s,0,0];P=np.concatenate([PA,PB]); fa=.5642*np.exp(-np.linalg.norm(P+[s,0,0],axis=1));fb=.5642*np.exp(-np.linalg.norm(P-[s,0,0],axis=1)); q=.5*(fa**2+fb**2)
    specks(o,cam,P,(1-k)*np.ones(len(P))+k*(a*fb-b*fa)**2/q,HC*.5+.5*cA/max(cA),.30)
    im+=o
SEP=PI([173.4,176,179,182,189.3,192.6,194.1,195.6],[9,5.2,3.4,2.6,2.6,.85,.85,1.9])
def Fx(t):
    if t<195.6:
        s=float(SEP(t)); R=2*s; cam=camera(lerp(17.5,12.5,ss(174.5,187,t))+9*ss(193,195.6,t)**2,.02+.10*math.sin((t-173)*.16),.16)
        k=ss(185.7,186.6,t); x1=-s+s*ss(186.8,189.0,t)      # you are found on your atom, then nearer and nearer the middle
        hot=float(np.clip(Etrip(R)/.15,0,1))*k; cA=(CY*(1-hot)+np.array([1.,.36,.22])*hot).astype(np.float32); cB=cA
        im=black(); twin(im,cam,s,x1,k,int(t*24),cA,cB); proton(im,cam,.6,.09,(-s,0,0)); proton(im,cam,.6,.09,(s,0,0))
        px,py,pz=proj([[x1,0,0]],cam); g=k*(1-ss(194.3,195.2,t)); glow(im,px[0],py[0],13,CY,1.1*g,2.2*g); 
        im*=ss(173.5,174.2,t)*(1-ss(195.1,195.6,t))
        def ov(o):
            text(o,'Calculated for two hydrogen atoms whose electrons have the same spin',W/2,90,'sans',27,(.62,.72,.82),win(t,186.4,194.9,.5,.4))
            px,py,pz=proj([[x1,0,0]],cam)
            text(o,'you',px[0],py[0]+62,'ital',42,(.75,.95,1),win(t,186.2,189.6,.3,.5)); text(o,'where your twin could be',proj([[s,0,0]],cam)[0][0]+60,py[0]-250,'ital',42,(.75,.95,1),win(t,186.4,189.6,.3,.5))
            rule(o,t,180.9,3,'No two in the same state.',4.6)
            a=win(t,189.2,195.0,.5,.4)
            if a>0:
                x0,y0,w,h=1330,930,440,250; l=o.copy(); cv2.line(l,(x0,y0),(x0+w,y0),(.6,.7,.8),2,cv2.LINE_AA);cv2.line(l,(x0,y0),(x0,y0-h),(.6,.7,.8),2,cv2.LINE_AA)
                rr=np.linspace(5.2,max(R,1.5),120); X=x0+(5.2-rr)/3.7*w; Y=y0-np.clip(Etrip(rr)/.17,0,1.1)*h*.95
                cv2.polylines(l,[np.round(np.stack([X,Y],1)*16).astype(np.int32)],False,(1.,.75,.55),4,cv2.LINE_AA,4); cv2.circle(l,(int(X[-1]),int(Y[-1])),9,(1.,.9,.8),-1,cv2.LINE_AA)
                o[:]=o*(1-a)+l*a; text(o,'energy cost',x0-6,y0-h-26,'ital',34,(1,.88,.78),a,'lm'); text(o,'closer together',x0+w/2,y0+32,'ital',34,(.8,.87,.95),a)
        return im,ov
    z=PI([195.6,196.5,197.4,198.3,199.2,200.0,203],np.log([2.6e-10,2.5e-9,8e-8,1e-5,1e-3,.030,.036]))
    w=float(np.exp(z(min(t,203)))); d=t-200.0; pr=1+(.35*math.exp(-d*5)*math.cos(d*16) if d>0 else 0)
    if t>200.3 or t>206: pr=min(pr,1.25)
    im=skinframe(w,.25+.62+(t-203)*.03,t,pr); im*=ss(195.6,196.0,t)
    return im,(lambda o:scalebar(o,w,win(t,195.9,200.6,.3,.5)))
# ---------------- G: ending ----------------
def G(t):
    if t<206.0:
        w=.036+.0005*(t-203); im=skinframe(w,.25+.62+(t-203)*.03,t,1.); return im*(1-ss(205.6,206.0,t)*1),None
    if t<208.35:
        im=black(); fdust(im,t,.10,.4,kick=6*(1-math.exp(-max(0,t-207.45)*1.6))); flash(im,t,207.45,col=(.62,.72,1.),p=.8); return im*(1-ss(208.15,208.35,t)),None
    if t<211.15:
        cam=camera(lerp(8,10,ss(208.3,211.2,t)),.9+(t-208)*.12,.25); im=cloud(cam,R=6.2,gain=.30,seed=int(t*24)); specks(im,cam,S1,np.ones(7000),HC,.34); proton(im,cam,.9)
        return im*ss(208.35,208.7,t)*(1-ss(210.95,211.15,t)),None
    if t<214.6:
        s=lerp(3.0,1.5,ss(211.2,213.8,t)); cam=camera(12,.1,.16); im=black(); twin(im,cam,s,0.,1.,int(t*24),CY,CY); proton(im,cam,.6,.09,(-s,0,0)); proton(im,cam,.6,.09,(s,0,0)); px,py,_=proj([[0,0,0]],cam); glow(im,px[0],py[0],13,CY,1.1,2.2)
        return im*ss(211.15,211.5,t)*(1-ss(214.2,214.6,t)),None
    lift=ss(219.3,221.6,t)*1.8; im=skinframe(.036+.0008*(min(t,219)-214)+.016*ss(219,223.5,t),1.0+(t-214)*.018,t,1.,lift,ss(218.9,221.,t)*1.0,0.,.0030*ss(219,223.5,t))
    im*=ss(214.6,215.2,t)*(1-ss(224.9,226.0,t))
    im*=1-.25*ss(220.8,221.8,t)
    def ov(o):
        a=win(t,221.0,225.6,.8,.7); text(o,'There are about 20,000,000,000,000,000,000,000,000,000',W/2,H-168,'serif',60,(1,1,1),a); text(o,'electrons in you.',W/2,H-92,'serif',60,(1,1,1),a)
    return im,ov
