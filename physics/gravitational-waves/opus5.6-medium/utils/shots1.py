from eng import *
import phys
TL={e['id']:(e['t0'],e['t1']) for e in json.load(open('/tmp/gw/src/tl.json'))}
def t0(i): return TL[i][0]
def t1(i): return TL[i][1]
S=np.asarray(make_sky())
_sb=None
def SB():
    global _sb
    if _sb is None:
        _sb=cv2.GaussianBlur(cv2.resize(S,(2048,1024),interpolation=cv2.INTER_AREA),(0,0),4).astype(f32)
    return _sb
def buf(): return np.zeros((Hh,W,3),f32)
def dbuf(): return np.full((Hh,W),1e9,f32)
def io(t,a,b,f=0.6,g=None): return float(ss(a,a+f,t)*(1-ss(b-(g or f),b,t)))
HALO=(0.6,0.75,1.0)

# ---- cinematic black holes (2x supersampled when hi) ----
def bh_frame(B,cam,gain,gw=0,ph=0,hi=True):
    if hi:
        o=np.zeros((Hh*3//2,W*3//2,3),f32); a=cam.arr(); a[12]*=1.5
        bh_render(o,S,a,B,gain,gw,ph); return cv2.resize(np.minimum(o,20),(W,Hh),interpolation=cv2.INTER_AREA)
    o=buf(); bh_render(o,S,cam.arr(),B,gain,gw,ph); return o
MU=.925   # lensed shots: total mass M = rs_total/2 in scene units
def orbit(tau,T0,sep0,inc,ph0=0):
    rate=phys.tau_of(sep0/MU)/T0; ta=max(tau,1e-4)*rate; s=float(phys.sep(ta))*MU; ph=ph0+float(phys.phase(ta))   # rate: M per second of film
    e1=np.array([0,1.0,0]); e2=np.array([math.sin(inc),0,math.cos(inc)])  # plane basis (inc=0 → edge-on vertical facing)
    d=e1*math.cos(ph)+e2*math.sin(ph); return s,d,ph
def pair(tau,T0,sep0,inc,ph0=0,r=(1.0,0.85)):
    s,d,ph=orbit(tau,T0,sep0,inc,ph0)
    m=r[0]+r[1]
    if tau<=0 or s<m:
        q=-tau; w=1+0.05*math.exp(-q*4)*math.cos(q*28)
        return np.array([[0,0,0,m*phys.Mf*w]]),1
    return np.array([[*(d*s*r[1]/m),r[0]],[*(-d*s*r[0]/m),r[1]]]),0

def shotA(t,fr):
    tm=1.95; tau=tm-t
    az=0.25+0.02*t; D=21-0.35*t
    c=Cam((-D*math.cos(az),-D*math.sin(az),3.0),(0,0,0),36)
    B,_=pair(tau,1.95,(phys.sep(.17/3.484e-4))*MU,.55,0.4)   # the last 0.17 s, as in the data
    q=t-tm; gw=0 if q<0 else 0.085*ss(0,.15,q)*math.exp(-q/2.6)+0.035*ss(5.6,6.6,q)*(1-ss(8,8.8,q))
    o=bh_frame(B,c,1.7,gw,q*9)
    if q>-0.02: 
        fl=math.exp(-max(q,0)*7); o+=o*fl*2.0
    y=post(o,fr,0.6,1.0,float(ss(0,0.35,t)*(1-ss(t0('a3')-0.75,t0('a3')-0.3,t))))
    text(y,'Sound: the signal LIGO recorded, slowed down and raised in pitch.  Ripples: colored and exaggerated.',W/2,Hh-58,27,io(t,2.7,t0('a3')-.6,.6)*.7)
    return y

# ---- galaxies ----
def gal_tex():
    n=256; y,x=(np.mgrid[0:n,0:n]-n/2+.5)/(n/2); r=np.hypot(x,y); th=np.arctan2(y,x); out=[]
    N=[cv2.resize(noise_tex(256,2.0,20+i),(n,n)) for i in range(6)]
    for i in range(6):
        if i<4:
            arm=0.5+0.5*np.cos(2*th-(5+i)*np.log(r+0.06)+i); arm=arm**1.7
            d=np.exp(-r*4.2)*(0.22+1.4*arm)*np.clip(1+0.45*N[i],0.1,3); b=np.exp(-(r/0.085)**1.2)*1.6
            col=d[...,None]*np.array([.50,.68,1.1])+b[...,None]*np.array([1.2,.9,.6])
        else: col=(np.exp(-(r*5)**0.8)*1.6)[...,None]*np.array([1.1,.82,.58])
        col*=np.clip((1-r)*4,0,1)[...,None]; out.append(col)
    return np.array(out,f32)
GT=None
@njit(fastmath=True)
def spr(out,T,P):
    # P: x,y,R,q,cos,sin,k,gain,tint
    H,W_=out.shape[0],out.shape[1]; n=T.shape[1]
    for s in range(P.shape[0]):
        x,y,R,q,c,sn,kk,g,ti=P[s]; k=int(kk)
        if R<1.0: g*=R*R; R=1.0
        for j in range(max(0,int(y-R)),min(H,int(y+R)+1)):
            for i in range(max(0,int(x-R)),min(W_,int(x+R)+1)):
                a=(i+.5-x)/R; b=(j+.5-y)/R; u=a*c+b*sn; v=(-a*sn+b*c)/q
                if u*u+v*v>=1: continue
                fu=(u*.5+.5)*(n-1); fv=(v*.5+.5)*(n-1); iu=int(fu);iv=int(fv); fu-=iu;fv-=iv
                iu=min(iu,n-2);iv=min(iv,n-2)
                for ch in range(3):
                    w=(T[k,iv,iu,ch]*(1-fu)+T[k,iv,iu+1,ch]*fu)*(1-fv)+(T[k,iv+1,iu,ch]*(1-fu)+T[k,iv+1,iu+1,ch]*fu)*fv
                    out[j,i,ch]+=w*g*(1+ti*(1-ch))
_r=np.random.default_rng(77); NG=1500
GP=np.stack([_r.uniform(-60,60,NG),_r.uniform(-34,34,NG),_r.uniform(0,220,NG)],-1)
GA=np.stack([_r.uniform(0.35,1.25,NG)**1.6,_r.uniform(0.22,1,NG),_r.uniform(0,6.28,NG),_r.integers(0,6,NG),_r.uniform(.5,1.3,NG),_r.uniform(-.25,.35,NG)],-1)
def galaxies(o,z,k=1500,gain=1.0,near=2.5):
    global GT
    if GT is None: GT=gal_tex()
    d=(GP[:,2]-z)%220+near*0.4; x=W/2+k*GP[:,0]/d; y=Hh/2+k*GP[:,1]/d; R=k*GA[:,0]/d
    f=ss(near*.4,near*2.5,d)*(1-ss(150,215,d))*gain
    m=(x>-R)&(x<W+R)&(y>-R)&(y<Hh+R)&(f>0.002)&(R<900)
    P=np.stack([x,y,R,GA[:,1],np.cos(GA[:,2]),np.sin(GA[:,2]),GA[:,3],f*GA[:,4],GA[:,5]],-1)[m]
    spr(o,GT,P.astype(np.float64)); return x,y,d
def rwarp(o,rad0,width,amp,cx=W/2,cy=Hh/2,lum=0.0):
    """radial ripple packet centred at rad0 px"""
    dx=_xx-cx; dy=_yy-cy; r=np.sqrt(dx*dx+dy*dy)+1e-3; q=(r-rad0)/width
    e=np.exp(-(q*0.55)**2); w=(np.cos(q*3.1)*e).astype(f32); s=amp*w/r
    y=cv2.remap(o,_xx+dx*s,_yy+dy*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if lum>0:
        a=np.clip(w,0,1)[...,None]; b=np.clip(-w,0,1)[...,None]
        y=y*(1+1.5*lum*a)+lum*(a**2*AMB*0.10+b**2*CYA*0.08)
    return y
from eng import _xx,_yy
def shotB1(t,fr):
    a=t0('a3')-0.3; q=t-a; o=buf(); o+=np.array([.0015,.0022,.0045],f32)
    galaxies(o,q*9.0+0.6*q*q,1500,.8)
    for k in range(4):
        R=((q*0.55+k*0.25)%1.0); o=rwarp(o,60+R**1.6*1500,40+150*R,(10+38*R)*math.sin(math.pi*min(1,R*1.1)) ,lum=0.32*math.sin(math.pi*R))
    e=14.75
    return post(o,fr,0.7,1.0,float(ss(0,.5,q)*(1-ss(e-0.3,e,t))))

# ---- Earth ----
_E=None
def earth_tex():
    global _E
    if _E is None:
        d='/tmp/gw/dl/globe/package/example/img/'
        f=lambda n:(cv2.imread(d+n)[...,::-1].astype(f32)/255)**2.2
        _E=(np.ascontiguousarray(f('earth-blue-marble.jpg')),np.ascontiguousarray(f('earth-night.jpg')),np.ascontiguousarray(f('earth-water.png')) if cv2.imread(d+'earth-water.png') is not None else None)
    return _E
@njit(parallel=True,fastmath=True)
def earth_render(out,dep,D,N,cam,sun,rot,R,hs_,wx,ax1,ax2,ax3,amp,wl,pos,wid):
    # wave travelling along ax3; strains along ax1/ax2.  applied as inverse deformation of ray
    H,W_=out.shape[0],out.shape[1]; p=cam[0:3];f=cam[3:6];r=cam[6:9];u=cam[9:12];k=cam[12]; h,w=D.shape[0],D.shape[1]
    sc=math.cos(rot);sn=math.sin(rot)
    for j in prange(H):
        for i in range(W_):
            a=(i+.5-W_/2)/k; b=-(j+.5-H/2)/k
            vx=f[0]+a*r[0]+b*u[0]; vy=f[1]+a*r[1]+b*u[1]; vz=f[2]+a*r[2]+b*u[2]
            q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
            # deform: use strain at closest approach point
            tc=-(p[0]*vx+p[1]*vy+p[2]*vz); qx=p[0]+vx*tc;qy=p[1]+vy*tc;qz=p[2]+vz*tc
            s3=qx*ax3[0]+qy*ax3[1]+qz*ax3[2]; e=math.exp(-((s3-pos)/wid)**2); st=amp*e*math.cos((s3-pos)/wl*6.2832)
            s1=qx*ax1[0]+qy*ax1[1]+qz*ax1[2]; s2=qx*ax2[0]+qy*ax2[1]+qz*ax2[2]
            ox=p[0]-st*s1*ax1[0]+st*s2*ax2[0]; oy=p[1]-st*s1*ax1[1]+st*s2*ax2[1]; oz=p[2]-st*s1*ax1[2]+st*s2*ax2[2]
            B=ox*vx+oy*vy+oz*vz; C=ox*ox+oy*oy+oz*oz-R*R; Dd=B*B-C
            dm=math.sqrt(max(0.0,C+R*R-B*B))
            if Dd>0 and B<0:
                t=-B-math.sqrt(Dd); x=(ox+vx*t)/R;y=(oy+vy*t)/R;z=(oz+vz*t)/R
                nl=x*sun[0]+y*sun[1]+z*sun[2]; vn=-(x*vx+y*vy+z*vz)
                X=x*sc+y*sn;Y=-x*sn+y*sc
                uu=(math.atan2(Y,X)/6.2831853+.5)*w-.5; vv=(.5-math.asin(max(-1.,min(1.,z)))/math.pi)*h-.5
                iu=int(math.floor(uu));iv=int(vv);fu=uu-iu;fv=vv-iv; i0=iu%w;i1=(iu+1)%w;j0=max(0,min(h-1,iv));j1=min(h-1,j0+1)
                dl=max(0.0,nl); tw=max(0.0,min(1.0,(nl+0.12)/0.25)); 
                at=(1-vn)**3.2
                cov=min(1.0,(R-dm)*k/(-B)+0.5) if dm<R else 0.0
                for c in range(3):
                    dd=(D[j0,i0,c]*(1-fu)+D[j0,i1,c]*fu)*(1-fv)+(D[j1,i0,c]*(1-fu)+D[j1,i1,c]*fu)*fv
                    nn=(N[j0,i0,c]*(1-fu)+N[j0,i1,c]*fu)*(1-fv)+(N[j1,i0,c]*(1-fu)+N[j1,i1,c]*fu)*fv
                    ac=(0.16,0.42,1.0)[c]
                    v=dd*dl*1.7+max(0.0,nn-0.012)*(1-tw)*2.6*((1.15,.95,.7)[c])+0.012*dd+at*ac*(0.10+1.5*max(0.0,nl+0.15))
                    hz=max(0.0,1-abs(st)*0) 
                    v=v*(1+abs(st)*((9.,4.,0.)[c] if st>0 else (0.,4.,9.)[c]))+abs(st)*((3.0,1.7,.6)[c] if st>0 else (.4,1.5,2.4)[c])*0.10*(0.3+at)
                    out[j,i,c]=v
                dep[j,i]=-B
            else:
                al=(dm-R)/R
                if B<0 and al<0.2:
                    x=(ox-vx*B)/dm;y=(oy-vy*B)/dm;z=(oz-vz*B)/dm; nl=max(0.0,x*sun[0]+y*sun[1]+z*sun[2]+0.2)
                    g=math.exp(-al/0.016)*(0.06+1.5*nl)
                    out[j,i,0]+=g*.2;out[j,i,1]+=g*.48;out[j,i,2]+=g*1.05
def unit(v): v=np.array(v,float); return v/np.linalg.norm(v)
def lattice(o,dep,c,pos,wl,wid,amp,ax,ext=3.6,n=15,gain=1.0,size=0.011,excl=1.05,lines=True):
    g=np.linspace(-ext,ext,n); P=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1)
    a1,a2,a3=ax
    s3=P@a3; st=amp*np.exp(-((s3-pos)/wid)**2)*np.cos((s3-pos)/wl*2*np.pi)
    s1=P@a1; s2=P@a2; Q=P+0.5*st[...,None]*(s1[...,None]*a1-s2[...,None]*a2)*2
    q=c.proj(Q); st_=st/max(amp,1e-6)
    col=np.array(ICE)*0.30+np.clip(st_,0,1)[...,None]*AMB*1.6+np.clip(-st_,0,1)[...,None]*CYA*1.3
    R=np.linalg.norm(P,axis=-1); fade=(1-ss(ext*0.75,ext*1.25,R))*(R>excl)
    z=q[...,2]; ix=np.clip(q[...,0].astype(int),0,W-1); iy=np.clip(q[...,1].astype(int),0,Hh-1)
    vis=(z>0.3)&(dep[iy,ix]>z-0.2); fade=fade*vis
    rad=c.k*size/np.maximum(z,.3)
    pts(o,np.stack([q[...,0],q[...,1],rad],-1).reshape(-1,3),(col*fade[...,None]*1.3*gain).reshape(-1,3))
    if lines:
        for ax_ in range(3):
            sl0=[slice(None)]*3; sl1=[slice(None)]*3; sl0[ax_]=slice(0,-1); sl1[ax_]=slice(1,None); sl0=tuple(sl0);sl1=tuple(sl1)
            m=(fade[sl0]*fade[sl1])>0.01
            segs(o,q[sl0][m][:,:2],q[sl1][m][:,:2],np.full(m.sum(),0.8),((col[sl0]+col[sl1])*0.5*(fade[sl0]*fade[sl1])[...,None]*0.16*gain)[m])
def shotB2(t,fr):
    a=14.7; b=t0('a4')-0.25; q=t-a
    o=buf(); az=2.6+0.035*q; D=5.6-0.12*q
    c=Cam((D*math.cos(az),D*math.sin(az),1.0),(0,0,0.05),36)
    sky_render(o,S,c.arr(),0.38); dep=dbuf(); Dt,N,_=earth_tex()
    ax=(unit([0,0,1]),unit(np.cross([0,0,1],c.r+0.25*c.f)),unit(c.r+0.25*c.f))
    pos=lerp(-7.5,7.5,(t-15.9)/(5.4)); amp=0.10
    earth_render(o,dep,Dt,N,c.arr(),unit(-c.r*0.75+c.u*0.35-c.f*0.15),1.2,1.0,0,0,*ax,amp,2.4,pos,2.0)
    lattice(o,dep,c,pos,2.4,2.0,0.13,ax,ext=3.4,n=14)
    y=post(o,fr,0.6,1.0,io(t,a,b,.45,.35)); text(y,'Stretching hugely exaggerated',W/2,Hh-58,27,io(t,a+.6,b,.5)*.7); return y

# ---- human figure (light points) ----
def fig_pts(n=60000):
    p='/tmp/gw/fig2.npy'
    if os.path.exists(p): return np.load(p)
    # x left-right, y front-back, z up. (a,b,ra,rb)
    J=[((0,-.01,1.595),(0,0.01,1.665),.084,.104),((0,0,1.46),(0,0,1.56),.052,.05),
       ((-.13,0,1.40),(.13,0,1.40),.075,.075),((0,0,1.12),(0,0,1.36),.125,.15),((0,0,.98),(0,0,1.12),.135,.12),((-.07,0,.93),(.07,0,.93),.115,.115)]
    for s in(-1,1):
        J+=[((s*.19,0,1.405),(s*.265,0.01,1.13),.056,.043),((s*.265,.01,1.13),(s*.30,-.05,.88),.042,.03),((s*.30,-.05,.88),(s*.308,-.065,.78),.036,.024),
            ((s*.095,0,.90),(s*.115,0,.50),.092,.058),((s*.115,0,.50),(s*.125,.02,.10),.056,.036),((s*.125,.03,.045),(s*.14,-.12,.03),.036,.026)]
    def sdf(P):
        d=None
        for a,b,ra,rb in J:
            a=np.array(a);b=np.array(b);ab=b-a;h=np.clip((P-a)@ab/(ab@ab),0,1); q=P-a-h[:,None]*ab
            if ra>.11 or (a[2]>1.3 and a[2]<1.42): q=q*np.array([1,1.25,1])
            e=np.linalg.norm(q,axis=1)-(ra+(rb-ra)*h)
            if d is None:d=e
            else:
                k=.035; hh=np.clip(.5+.5*(d-e)/k,0,1); d=d*(1-hh)+e*hh-k*hh*(1-hh)
        return d
    r=np.random.default_rng(3); out=[]; tot=0
    def grad(P):
        e=1e-3; return np.stack([sdf(P+np.eye(3)[i]*e)-sdf(P-np.eye(3)[i]*e) for i in range(3)],-1)/(2*e)
    while tot<n:
        P=np.stack([r.uniform(-.42,.42,400000),r.uniform(-.25,.25,400000),r.uniform(-.02,1.8,400000)],-1)
        d=sdf(P); P=P[np.abs(d)<.012]
        for _ in range(3): g=grad(P); P=P-sdf(P)[:,None]*g/np.maximum((g**2).sum(1),.2)[:,None]
        g=grad(P); g/=np.linalg.norm(g,axis=1)[:,None]; out.append(np.concatenate([P,g],1)); tot+=len(P)
    a=np.concatenate(out)[:n]; np.save(p,a); return a
FIG=fig_pts()
_fr=np.random.default_rng(8).uniform(.55,1.45,len(FIG))
def figure(o,c,base,scale,h,gain=1.0,rot=0.0,tint=None):
    """h>0: taller & thinner"""
    P=FIG[:,:3].copy(); N=FIG[:,3:]
    cz=.88; P[:,2]=(P[:,2]-cz)*(1+h/2)+cz*(1+0*h); P[:,0]*=1-h/2
    cr,sr=math.cos(rot),math.sin(rot); R=np.array([[cr,-sr,0],[sr,cr,0],[0,0,1]])
    P=P@R.T*scale+np.array(base); N=N@R.T
    v=c.p-P; v/=np.linalg.norm(v,axis=1)[:,None]; nv=(N*v).sum(1); vis=nv>-0.05
    rim=np.clip(1-nv,0,1)**2.2; key=np.clip(N@unit(c.u*.5-c.r*.7-c.f*.35),0,1)
    b=(0.03+0.60*rim+0.16*key)*_fr*vis
    col=np.array([.55,.76,1.0])*b[:,None]
    if tint is not None: col=col*(1-abs(tint[1]))+b[:,None]*np.array(tint[0])*abs(tint[1])
    q=c.proj(P); pr=c.k/q[:,2]*scale
    r=np.maximum(0.0042*pr,.45); pts(o,np.stack([q[:,0],q[:,1],r],-1)[vis],(col*gain*0.34*(520/pr.mean())**0.5*np.minimum(1,(pr/330)[:,None])**0.8)[vis])
def strain_col(h,a=0.25): 
    x=max(-1,min(1,h/a)); return (AMB*1.25,x*0.75) if x>0 else (CYA*1.15,-x*0.75)
def shotC(t,fr):
    a=t0('a4')-0.25; b=t0('a5')-0.35; q=t-a; o=buf()
    c=Cam((0,-4.6+0.1*q,1.05),(0,0,.92),34); sky_render(o,S,c.arr(),0.3)
    # chirp-like strain through ~24.0
    tm=24.95; tau=tm-t
    if tau>0: h=0.34*(0.35+0.65*ss(2.8,0.2,tau))*ss(2.75,2.2,tau)*math.sin(-9.2*max(tau,.02)**0.625*1.35+2.0)
    else: h=0.34*math.exp(tau*9)*math.cos(-tau*34)*0.9
    for k in range(3):
        d=(q*.9+k/3)%1
    figure(o,c,(0,0,0),1.0,h,1.15,0.18,strain_col(h,.3))
    # faint surrounding ring
    th=np.linspace(0,2*np.pi,181); P=np.stack([1.12*np.cos(th)*(1-h/2),0*th,.88+1.12*np.sin(th)*(1+h/2)],-1)
    poly(o,c.proj(P),1.3,np.array(strain_col(h,.3)[0])*0.6*abs(strain_col(h,.3)[1])+np.array(ICE)*.10)
    y=post(o,fr,.7,1.0,io(t,a,b,.35,.5)); text(y,'Hugely exaggerated',W/2,Hh-58,27,io(t,a+.6,b,.5)*.7); return y
# ---- title ----
def shotD(t,fr):
    a=t0('a5')-.4; b=t0('b1')-0.45; o=buf(); c=Cam((-1,.02*(t-a),0),(0,0.02*(t-a),.35),46); sky_render(o,S,c.arr(),.35)
    y=post(o,fr,.6,1.0,io(t,a,b,.8,.6)); st=t1('a5')+.15
    A=io(t,st,b,.7,.6)
    if A>0:
        L=np.zeros((Hh,W,3),f32); text(L,'GRAVITATIONAL WAVES',W/2,Hh/2,108,1.0,'ExtraLight',(1,1,1),'mm',18)
        q=t-st; env=0.16*math.exp(-q*0.55)
        w=np.sin(_xx/210-q*7.5)*env*np.exp(-((_xx-(q*1500-300))/900)**2*0.25)
        M=cv2.remap(L,_xx.astype(f32),(Hh/2+(_yy-Hh/2)/(1+w*3.0)).astype(f32),cv2.INTER_CUBIC)
        wc=np.clip(w[...,None]*7,-1,1); col=np.array([.95,.97,1.])+np.clip(wc,0,1)*(AMB-1)*.8+np.clip(-wc,0,1)*(CYA-1)*.8
        g=cv2.GaussianBlur(M,(0,0),14)
        y=np.clip(y*(1-M*A)+M*A*col+g*A*.35*col,0,1)
    return y
