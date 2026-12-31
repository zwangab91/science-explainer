from paths import p as pp
import numpy as np, cv2, math, os, json
from numba import njit, prange
from PIL import Image, ImageDraw, ImageFont
W,Hh=1920,1080
FPS=24
f32=np.float32
AMB=np.array([1.0,0.62,0.28],f32); CYA=np.array([0.30,0.78,1.0],f32); ICE=np.array([0.62,0.78,1.0],f32)

def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def mixv(a,b,t): return np.asarray(a,float)*(1-t)+np.asarray(b,float)*t

class Cam:
    def __init__(s,pos,look,fov=40,up=(0,0,1),roll=0):
        s.p=np.array(pos,float); f=np.array(look,float)-s.p; f/=np.linalg.norm(f)
        r=np.cross(f,np.array(up,float)); r/=np.linalg.norm(r); u=np.cross(r,f)
        c,sn=math.cos(roll),math.sin(roll); r,u=c*r+sn*u,-sn*r+c*u
        s.f,s.r,s.u=f,r,u; s.k=(Hh/2)/math.tan(math.radians(fov/2))
    def arr(s): return np.concatenate([s.p,s.f,s.r,s.u,[s.k]]).astype(np.float64)
    def proj(s,P):
        d=np.asarray(P,float)-s.p; z=d@s.f; zz=np.where(z>1e-3,z,1e-3)
        return np.stack([W/2+s.k*(d@s.r)/zz, Hh/2-s.k*(d@s.u)/zz, z],-1)

# ---------- sky map ----------
def noise_tex(n,beta,seed,h=None):
    h=h or n; r=np.random.default_rng(seed)
    F=np.fft.rfft2(r.standard_normal((h,n)))
    ky=np.fft.fftfreq(h)[:,None]*h; kx=np.fft.rfftfreq(n)[None]*n
    k=np.sqrt(kx**2+ky**2); k[0,0]=1; F*=k**(-beta/2); F[0,0]=0
    a=np.fft.irfft2(F,(h,n)); return ((a-a.mean())/a.std()).astype(f32)
def make_sky():
    p=pp('work/sky.npy')
    if os.path.exists(p): return np.load(p,mmap_mode='r')
    w,h=8192,4096
    n1=cv2.resize(noise_tex(2048,3.0,1,1024),(w,h),interpolation=cv2.INTER_CUBIC)
    n2=cv2.resize(noise_tex(4096,2.5,2,2048),(w,h),interpolation=cv2.INTER_CUBIC)
    n3=cv2.resize(noise_tex(2048,3.2,3,1024),(w,h),interpolation=cv2.INTER_CUBIC)
    lat=(0.5-(np.arange(h)+.5)/h)*np.pi; lon=np.arange(w)/w*2*np.pi
    b=lat[:,None]-0.10*np.sin(lon*2+1)[None]+0.05*n1
    band=np.exp(-(b/0.24)**2); core=np.exp(-(b/0.10)**2)*(0.6+0.4*np.cos(lon-np.pi)[None])
    dust=np.clip(1-1.0*np.clip(n2*0.9+0.35,0,2)*np.exp(-((b-0.02)/0.11)**2),0.06,1)
    base=(band*(0.55+0.22*n1)+0.9*core).clip(0)*dust
    img=np.zeros((h,w,3),f32)
    warm=np.array([1.0,0.72,0.50],f32); cool=np.array([0.36,0.50,0.95],f32)
    m=np.clip(0.5+0.35*n3,0,1)[...,None]*np.exp(-(b/0.2)**2)[...,None]
    img+=(base[...,None]*(cool*(1-m)+warm*m)*0.11).astype(f32)
    img+=np.clip(n3-1.0,0,3)[...,None]*band[...,None]*np.array([0.05,0.012,0.03],f32)
    img+=np.array([0.0022,0.0032,0.0065],f32)
    r=np.random.default_rng(5); N=260000
    u=r.random(N)*w; z=r.uniform(-1,1,N); la=np.arcsin(z)
    gal=r.random(N)<0.6; la=np.where(gal,r.normal(0,0.16,N),la)
    v=(0.5-la/np.pi)*h; mag=r.pareto(1.35,N)*0.055+0.03; mag=np.minimum(mag,14)
    T=r.random(N); col=np.stack([0.7+0.5*T,0.82+0.1*T,1.25-0.6*T],-1)
    st=np.zeros_like(img)
    ix=u.astype(int)%w; iy=np.clip(v.astype(int),0,h-1)
    np.add.at(st,(iy,ix),(mag[:,None]*col).astype(f32))
    img+=cv2.GaussianBlur(st,(0,0),0.75)*3.2
    np.save(p,img); return img

@njit(fastmath=True,inline='always')
def skyl(S,x,y,z):
    h,w=S.shape[0],S.shape[1]
    u=(math.atan2(y,x)/(2*math.pi)+0.5)*w-0.5; v=(0.5-math.asin(max(-1.0,min(1.0,z)))/math.pi)*h-0.5
    iu=int(math.floor(u)); iv=int(math.floor(v)); fu=u-iu; fv=v-iv
    i0=iu%w; i1=(iu+1)%w; j0=min(max(iv,0),h-1); j1=min(max(iv+1,0),h-1)
    a=(1-fu)*(1-fv); b=fu*(1-fv); c=(1-fu)*fv; d=fu*fv
    return (a*S[j0,i0,0]+b*S[j0,i1,0]+c*S[j1,i0,0]+d*S[j1,i1,0],
            a*S[j0,i0,1]+b*S[j0,i1,1]+c*S[j1,i0,1]+d*S[j1,i1,1],
            a*S[j0,i0,2]+b*S[j0,i1,2]+c*S[j1,i0,2]+d*S[j1,i1,2])

@njit(parallel=True,fastmath=True)
def sky_render(out,S,cam,gain):
    H,W_=out.shape[0],out.shape[1]; f=cam[3:6];r=cam[6:9];u=cam[9:12];k=cam[12]
    for j in prange(H):
        for i in range(W_):
            a=(i+.5-W_/2)/k; b=-(j+.5-H/2)/k
            x=f[0]+a*r[0]+b*u[0]; y=f[1]+a*r[1]+b*u[1]; z=f[2]+a*r[2]+b*u[2]
            n=1/math.sqrt(x*x+y*y+z*z); c=skyl(S,x*n,y*n,z*n)
            out[j,i,0]=c[0]*gain; out[j,i,1]=c[1]*gain; out[j,i,2]=c[2]*gain

# ---------- lensed black holes ----------
@njit(parallel=True,fastmath=True)
def bh_render(out,S,cam,B,gain,gw,phase):
    # B: n x 4 (x,y,z,rs); gw: ripple amplitude on background
    H,W_=out.shape[0],out.shape[1]; p=cam[0:3];f=cam[3:6];r=cam[6:9];u=cam[9:12];k=cam[12]; n=B.shape[0]
    for j in prange(H):
        for i in range(W_):
            a=(i+.5-W_/2)/k; b=-(j+.5-H/2)/k
            vx=f[0]+a*r[0]+b*u[0]; vy=f[1]+a*r[1]+b*u[1]; vz=f[2]+a*r[2]+b*u[2]
            q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
            x,y,z=p[0],p[1],p[2]; hit=False
            mn=1e9
            for s in range(260):
                ax=ay=az=0.0; m=1e9; out_=True
                for q_ in range(n):
                    dx=x-B[q_,0];dy=y-B[q_,1];dz=z-B[q_,2];rs=B[q_,3]
                    r2=dx*dx+dy*dy+dz*dz; rr=math.sqrt(r2)
                    if rr<rs*1.01: hit=True
                    cx=dy*vz-dz*vy; cy=dz*vx-dx*vz; cz=dx*vy-dy*vx
                    h2=cx*cx+cy*cy+cz*cz
                    g=-1.5*rs*h2/(r2*r2*rr)
                    ax+=g*dx;ay+=g*dy;az+=g*dz
                    m=min(m,rr/ (1.0) - 0.0*rs)
                    if (dx*vx+dy*vy+dz*vz)<0 or rr<30*rs: out_=False
                if hit or out_: break
                dt=0.14*m
                vx+=ax*dt;vy+=ay*dt;vz+=az*dt
                q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
                x+=vx*dt;y+=vy*dt;z+=vz*dt
            if hit:
                out[j,i,0]=0;out[j,i,1]=0;out[j,i,2]=0
            else:
                if gw>0:
                    rad=math.sqrt(a*a+b*b)+1e-5; th=math.atan2(b,a)
                    w=gw*math.sin(rad*34-phase-2*th)*math.exp(-rad*0.6)*min(1.0,rad*5)
                    ex=(r[0]*a+u[0]*b)/rad*w; ey=(r[1]*a+u[1]*b)/rad*w; ez=(r[2]*a+u[2]*b)/rad*w
                    vx+=ex;vy+=ey;vz+=ez
                    q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
                    gn=gain; ga=1+max(0.0,w)*26-max(0.0,-w)*5; gb=1+max(0.0,-w)*24-max(0.0,w)*4
                else: gn=gain;ga=1.0;gb=1.0
                c=skyl(S,vx,vy,vz)
                out[j,i,0]=c[0]*gn*max(0.2,ga); out[j,i,1]=c[1]*gn*(0.5*abs(ga)+0.5*abs(gb)); out[j,i,2]=c[2]*gn*max(0.2,gb)

# ---------- height field fabric ----------
@njit(fastmath=True,inline='always')
def hs(T,L,x,y):
    n=T.shape[0]; u=(x/L*0.5+0.5)*(n-1); v=(y/L*0.5+0.5)*(n-1)
    if u<0 or v<0 or u>=n-1 or v>=n-1: return 0.0
    i=int(u); j=int(v); a=u-i; b=v-j
    return (T[j,i]*(1-a)+T[j,i+1]*a)*(1-b)+(T[j+1,i]*(1-a)+T[j+1,i+1]*a)*b
@njit(fastmath=True,inline='always')
def gl(x,g,w,fw):
    d=abs(x/g-math.floor(x/g+0.5))*g
    ww=max(w,fw*0.75); return min(1.0,w/ww)*math.exp(-(d/ww)**2)
@njit(parallel=True,fastmath=True)
def fab_render(out,dep,S,SB,T,C,L,zmin,zmax,cam,P,G,fog,gain):
    # T height, C colour-signal, P: lights n x 7 (x,y,z,r,g,b,falloff), G grid spacing
    H,W_=out.shape[0],out.shape[1]; p=cam[0:3];f=cam[3:6];r=cam[6:9];u=cam[9:12];k=cam[12]
    e=2*L/T.shape[0]*1.5
    for j in prange(H):
        for i in range(W_):
            a=(i+.5-W_/2)/k; b=-(j+.5-H/2)/k
            vx=f[0]+a*r[0]+b*u[0]; vy=f[1]+a*r[1]+b*u[1]; vz=f[2]+a*r[2]+b*u[2]
            q=1/math.sqrt(vx*vx+vy*vy+vz*vz); vx*=q;vy*=q;vz*=q
            sk=skyl(S,vx,vy,vz); dep[j,i]=1e9
            cr=sk[0]*gain;cg=sk[1]*gain;cb=sk[2]*gain
            if vz<-1e-4:
                t0=max(0.0,(zmax-p[2])/vz); t1=(zmin-p[2])/vz
                hit=False; t=t0
                if t1<3000:
                    N=70; dt=(t1-t0)/N; tp=t0
                    for s in range(N+1):
                        t=t0+dt*s
                        if p[2]+vz*t<hs(T,L,p[0]+vx*t,p[1]+vy*t): hit=True;break
                        tp=t
                    lo=tp;hi=t
                    for s in range(9):
                        md=.5*(lo+hi)
                        if p[2]+vz*md<hs(T,L,p[0]+vx*md,p[1]+vy*md): hi=md
                        else: lo=md
                    t=hi
                    x=p[0]+vx*t;y=p[1]+vy*t;z=p[2]+vz*t
                    gx=(hs(T,L,x+e,y)-hs(T,L,x-e,y))/(2*e); gy=(hs(T,L,x,y+e)-hs(T,L,x,y-e))/(2*e)
                    nn=1/math.sqrt(gx*gx+gy*gy+1); nx=-gx*nn;ny=-gy*nn;nz=nn
                    cs=hs(C,L,x,y)
                    dn=vx*nx+vy*ny+vz*nz
                    fr=0.03+0.6*(1-min(1.0,abs(dn)))**4
                    rx=vx-2*dn*nx;ry=vy-2*dn*ny;rz=abs(vz-2*dn*nz)
                    rs=skyl(SB,rx,ry,rz)
                    A=max(0.0,min(1.0,cs)); Bc=max(0.0,min(1.0,-cs)); A=A*A*(1.6-0.6*A); Bc=Bc*Bc*(1.6-0.6*Bc)
                    er=0.0022+0.17*A+0.002*Bc; eg=0.0042+0.088*A+0.05*Bc; eb=0.011+0.018*A+0.12*Bc
                    rx_=er*0.55+rs[0]*fr*1.5; gx_=eg*0.55+rs[1]*fr*1.5; bx_=eb*0.55+rs[2]*fr*1.5
                    fw=t/k; fwv=fw/max(0.03,abs(dn))
                    # anisotropic footprint
                    vh=math.sqrt(vx*vx+vy*vy)+1e-9; ca=abs(vx/vh);sa=abs(vy/vh)
                    fx=fw*sa+fwv*ca; fy=fw*ca+fwv*sa
                    g=max(gl(x,G,G*0.014,fx),gl(y,G,G*0.014,fy))
                    g5=max(gl(x,G/5,G*0.004,fx),gl(y,G/5,G*0.004,fy))*0.22
                    lr=0.20+1.5*A+0.0*Bc; lg=0.33+0.85*A+0.75*Bc; lb=0.62+0.25*A+1.35*Bc
                    ln=(g+g5)*0.55
                    rx_+=ln*lr;gx_+=ln*lg;bx_+=ln*lb
                    for s in range(P.shape[0]):
                        dx=P[s,0]-x;dy=P[s,1]-y;dz=P[s,2]-z; d2=dx*dx+dy*dy+dz*dz; di=1/math.sqrt(d2)
                        nl=max(0.0,(dx*nx+dy*ny+dz*nz)*di); fa=nl/(1+d2/P[s,6]**2)
                        sp=max(0.0,(dx*rx+dy*ry+dz*(vz-2*dn*nz))*di)**40*2.0/(1+d2/P[s,6]**2)
                        w=fa*(0.10+1.6*ln)+sp
                        rx_+=w*P[s,3];gx_+=w*P[s,4];bx_+=w*P[s,5]
                    # key light specular (cool, far)
                    sp=max(0.0,rx*0.35+ry*0.75+rz*0.56)**14*0.10
                    rx_+=sp*0.5;gx_+=sp*0.7;bx_+=sp*1.0
                    F=math.exp(-(t/fog)**2)
                    edge=max(abs(x),abs(y))/L; F*=1-min(1.0,max(0.0,(edge-0.75)/0.24))
                    cr=cr*(1-F)+rx_*F;cg=cg*(1-F)+gx_*F;cb=cb*(1-F)+bx_*F
                    dep[j,i]=(t*(vx*f[0]+vy*f[1]+vz*f[2])) if F>0.02 else 1e9
            out[j,i,0]=cr;out[j,i,1]=cg;out[j,i,2]=cb

@njit(fastmath=True)
def orb(out,dep,cx,cy,rad,z,mode,cr,cg,cb,ph,NT):
    # mode 0 sun, 1 black hole w/ rim, 2 glossy bead
    H,W_=out.shape[0],out.shape[1]
    R=rad*1.25+3
    for j in range(max(0,int(cy-R)),min(H,int(cy+R)+2)):
        for i in range(max(0,int(cx-R)),min(W_,int(cx+R)+2)):
            dx=(i+.5-cx)/rad; dy=-(j+.5-cy)/rad; d=math.sqrt(dx*dx+dy*dy)
            if dep[j,i]<z-0: 
                continue
            cov=min(1.0,max(0.0,(1-d)*rad+0.5))
            if mode==1:
                rim=math.exp(-((d-1.03)/(0.035+0.9/rad))**2)
                o=cov
                out[j,i,0]=out[j,i,0]*(1-o)+rim*cr; out[j,i,1]=out[j,i,1]*(1-o)+rim*cg; out[j,i,2]=out[j,i,2]*(1-o)+rim*cb
            elif cov>0:
                nz=math.sqrt(max(0.0,1-d*d))
                if mode==0:
                    n=NT.shape[0]; lx=math.atan2(dx,nz)/6.28+ph; ly=math.asin(max(-1.0,min(1.0,dy)))/6.28
                    tx=NT[int((ly%1)*n)%n,int((lx%1)*n)%n]; l=(0.35+0.65*nz)*(1+0.20*tx)
                    a,b,c=cr*l,cg*l*(0.72+0.28*nz),cb*l*(0.5+0.5*nz)
                else:
                    df=max(0.0,dx*-0.45+dy*0.65+nz*0.6); hx,hy,hz=-0.25,0.37,0.89
                    sp=max(0.0,dx*hx+dy*hy+nz*hz)**60; fr=(1-nz)**3
                    l=0.05+0.75*df; a=cr*l+sp*1.6+fr*0.25;b=cg*l+sp*1.7+fr*0.4;c=cb*l+sp*1.8+fr*0.7
                out[j,i,0]=out[j,i,0]*(1-cov)+a*cov;out[j,i,1]=out[j,i,1]*(1-cov)+b*cov;out[j,i,2]=out[j,i,2]*(1-cov)+c*cov
                if cov>0.5: dep[j,i]=z
NT=noise_tex(512,2.4,9)
@njit(fastmath=True)
def glow(out,cx,cy,s,cr,cg,cb,p):
    H,W_=out.shape[0],out.shape[1]; R=s*9
    for j in range(max(0,int(cy-R)),min(H,int(cy+R)+1)):
        for i in range(max(0,int(cx-R)),min(W_,int(cx+R)+1)):
            d2=((i+.5-cx)**2+(j+.5-cy)**2)/(s*s); e=max(0.0,1-d2/81.0)
            w=e*e/(1+d2)**p
            out[j,i,0]+=w*cr;out[j,i,1]+=w*cg;out[j,i,2]+=w*cb
@njit(fastmath=True)
def pts(out,P,C):
    # P: x,y,radius(px); C rgb. gaussian AA splats
    H,W_=out.shape[0],out.shape[1]
    for q in range(P.shape[0]):
        x,y,r=P[q,0],P[q,1],P[q,2]
        if not(x>-50 and x<W_+50 and y>-50 and y<H+50): continue
        rr=max(r,0.6); g=(r/rr)**2; R=int(rr*2.6+1.5)
        for j in range(max(0,int(y)-R),min(H,int(y)+R+1)):
            for i in range(max(0,int(x)-R),min(W_,int(x)+R+1)):
                w=g*math.exp(-((i+.5-x)**2+(j+.5-y)**2)/(rr*rr))
                out[j,i,0]+=w*C[q,0];out[j,i,1]+=w*C[q,1];out[j,i,2]+=w*C[q,2]
@njit(fastmath=True)
def segs(out,A,B,w,C):
    # additive AA segments, width px gaussian
    H,W_=out.shape[0],out.shape[1]
    for q in range(A.shape[0]):
        x0,y0,x1,y1=A[q,0],A[q,1],B[q,0],B[q,1]; ww=max(w[q],0.7); g=w[q]/ww; R=ww*2.6+1
        if not (abs(x0)<9000 and abs(x1)<9000 and abs(y0)<9000 and abs(y1)<9000): continue
        dx=x1-x0;dy=y1-y0;l2=dx*dx+dy*dy+1e-9
        for j in range(max(0,int(min(y0,y1)-R)),min(H,int(max(y0,y1)+R)+1)):
            for i in range(max(0,int(min(x0,x1)-R)),min(W_,int(max(x0,x1)+R)+1)):
                px=i+.5-x0;py=j+.5-y0; t=(px*dx+py*dy)/l2
                if t<0 or t>=1: continue
                d2=(px-t*dx)**2+(py-t*dy)**2
                if d2>R*R: continue
                v=g*math.exp(-d2/(ww*ww))
                out[j,i,0]+=v*C[q,0];out[j,i,1]+=v*C[q,1];out[j,i,2]+=v*C[q,2]
def poly(out,P,w,c,a=1.0):
    P=np.asarray(P,float); n=len(P)-1
    if n<1: return
    ww=np.full(n,float(w)) if np.isscalar(w) else np.asarray(w,float)[:n]
    c=np.asarray(c,float); C=np.broadcast_to(c*1.0,(n,3)).copy() if c.ndim==1 else c[:n].copy()
    segs(out,P[:-1,:2],P[1:,:2],ww,C*(a if np.isscalar(a) else np.asarray(a)[:n,None]))

# ---------- post ----------
_yy,_xx=np.mgrid[0:Hh,0:W].astype(f32)
_v=((_xx-W/2)/(W/2))**2*0.55+((_yy-Hh/2)/(Hh/2))**2*0.35
VIG=(1-0.55*np.clip(_v,0,1)**1.3)[...,None].astype(f32)
_gr=[np.random.default_rng(100+i).standard_normal((Hh,W,1)).astype(f32) for i in range(6)]
_gr=[cv2.GaussianBlur(g,(0,0),0.7)[...,None]*2.0 for g in _gr]
def post(img,fr,bloom=0.55,expo=1.0,fade=1.0):
    x=img*expo
    np.nan_to_num(x,copy=False); 
    s=cv2.resize(np.minimum(x,12),(W//2,Hh//2),interpolation=cv2.INTER_AREA); acc=0
    cur=s
    for i,w in enumerate((0.30,0.26,0.20,0.14,0.10)):
        b=cv2.GaussianBlur(cur,(0,0),2.2)
        acc=acc+w*cv2.resize(b,(W,Hh),interpolation=cv2.INTER_LINEAR)
        if i<4: cur=cv2.resize(b,(b.shape[1]//2,b.shape[0]//2),interpolation=cv2.INTER_AREA)
    x=x*(1-0.25*bloom)+acc*bloom
    x*=VIG
    x=x*1.15
    y=(x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14)  # ACES
    y=np.clip(y,0,1)**(1/2.2)
    y+=_gr[fr%6]*0.011*(1.1-y)
    return np.clip(y*fade,0,1)
_fc={}
def font(sz,wt='Light',disp=True):
    k=(sz,wt)
    if k not in _fc: _fc[k]=ImageFont.truetype(pp('fonts',f'InterDisplay-{wt}.otf'),sz)
    return _fc[k]
_tc={}
def text(y,s,x,yy,sz=40,a=1.0,wt='Light',col=(0.93,0.95,1.0),anchor='mm',track=0):
    if a<=0.003: return
    k=(s,sz,wt,track)
    if k not in _tc:
        f=font(sz,wt); wd=sum(f.getlength(c)+track for c in s)-track if track else f.getlength(s)
        im=Image.new('L',(int(wd)+40,int(sz*1.7))); d=ImageDraw.Draw(im)
        if track:
            cx=20
            for c in s: d.text((cx,sz*0.85),c,font=f,fill=255,anchor='lm'); cx+=f.getlength(c)+track
        else: d.text((20,sz*0.85),s,font=f,fill=255,anchor='lm')
        m=np.asarray(im,f32)/255; _tc[k]=(m,cv2.GaussianBlur(m,(0,0),sz*0.18))
    m,sh=_tc[k]; h,w=m.shape
    X=x-w/2 if anchor[0]=='m' else (x-20 if anchor[0]=='l' else x-w+20); Y=yy-h/2
    xi,yi=int(round(X)),int(round(Y))
    x0,y0=max(0,xi),max(0,yi); x1,y1=min(W,xi+w),min(Hh,yi+h)
    if x1<=x0 or y1<=y0: return
    mm=m[y0-yi:y1-yi,x0-xi:x1-xi,None]*a; s2=sh[y0-yi:y1-yi,x0-xi:x1-xi,None]*a*0.5
    r=y[y0:y1,x0:x1]; r*=(1-s2); r+=mm*(np.array(col,f32)-r)
