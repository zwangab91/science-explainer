import ctypes as ct,numpy as np,os
from scipy.integrate import solve_ivp
from oid import denoise
_l=ct.CDLL('./he.so');fp=np.ctypeslib.ndpointer('f4',flags='C');I=ct.c_int
_l.render.argtypes=[I]*4+[fp,fp,I,fp,I,fp,I,fp,I,fp,I,fp,I,fp,fp,fp,fp];_l.render.restype=None
VAC,GL,HE=0,1,2
def prof(pts,mA,mB,mat=2,col=(1,1,1),ro=.3,film=0,s0=0.,smooth=True,side=1):
    """pts (n,2) r,y. normal = side * (dy,-dr) (right-hand of travel)"""
    p=np.asarray(pts,float);d=np.diff(p,axis=0);L=np.hypot(*d.T);n=side*np.stack([d[:,1],-d[:,0]],1)/L[:,None]
    if smooth and len(p)>2:
        v=np.zeros_like(p);v[:-1]+=n;v[1:]+=n;v/=np.linalg.norm(v,axis=1,keepdims=True);n0,n1=v[:-1],v[1:]
    else: n0=n1=n
    s=np.concatenate([[0],np.cumsum(L)])+s0;k=len(d);f=np.broadcast_to(film,(k,))
    return np.column_stack([p[:-1],p[1:],n0,n1,np.full(k,mA),np.full(k,mB),np.full(k,mat),s[:-1],s[1:],f,np.tile(np.array([*col,ro],float),(k,1))]).astype('f4')
class Scene:
    def __init__(s): s.S=[];s.G=[];s.n=0;s.sp=[];s.bx=[];s.cy=[]
    def add(s,seg,x=0,y=0,z=0,flag=0,chunk=6):
        for i in range(0,len(seg),chunk):
            q=seg[i:i+chunk];r=q[:,[0,2]];yy=q[:,[1,3]];s.G.append([x,y,z,r.min(),r.max(),yy.min(),yy.max(),s.n,s.n+len(q),flag]);s.S.append(q);s.n+=len(q)
    def sph(s,c,r,mA=HE,mB=HE,mat=2,col=(1,1,1),ro=.3): s.sp.append([*c,r,mA,mB,mat,*col,ro])
    def box(s,c,d,mat=0,col=(.5,)*3,ro=.4,R=np.eye(3)): s.bx.append([*c,*np.asarray(R).ravel(),*d,mat,*col,ro])
    def cyl(s,a,b,r,mat=3,col=(.5,)*3,ro=.4): s.cy.append([*a,*b,r,mat,*col,ro])
def arc(cx,cy,R,a0,a1,n): a=np.linspace(a0,a1,n+1);return np.stack([cx+R*np.cos(a),cy+R*np.sin(a)],1)
# ---- hero cup: inner radius .5 cm, wall .08, round bottom, rim rounded. y=0 is the outside bottom
RI,RO,HC=.5,.58,3.4;CB=.58
IN_=np.concatenate([arc(0,CB,RI,-np.pi/2,0,12)]);IN_[0,0]=0
OUT_=arc(0,CB,RO,-np.pi/2,0,14);OUT_[0,0]=0
RIM=arc((RI+RO)/2,HC,.04,0,np.pi,8) # outer -> inner
LC=.0482
# pendant drops under a flat, wetted base (Young-Laplace), lengths in cm
def _pend(b):
    f=lambda s,y:[np.cos(y[2]),np.sin(y[2]),2*b-y[1]-(np.sin(y[2])/y[0] if y[0]>1e-6 else b),np.pi*y[0]**2*np.sin(y[2])]
    s=solve_ivp(f,(0,9),[1e-9,0,0,0],max_step=.03,rtol=1e-8);ph=s.y[2];i=np.where((ph[1:]<=0)&(ph[:-1]>0))[0][0];return s.y[0][:i+1]*LC,s.y[1][:i+1]*LC,s.y[3][i]*LC**3
_B=np.linspace(.04,.80,40);_P=[_pend(b) for b in _B];_VV=np.array([p[2] for p in _P])
VMAX=_VV[-1]
def pendant(v,n=16):
    b=np.interp(v*VMAX,_VV,_B);r,z,_=_pend(b);u=np.linspace(0,1,n+1);i=np.linspace(0,len(r)-1,n+1);r=np.interp(i,np.arange(len(r)),r);z=np.interp(i,np.arange(len(z)),z);r[0]=0
    return np.stack([r,z-z[-1]],1) # tip first, top at y=0
def under(r): r=np.minimum(r,RO*.999);return CB-np.sqrt(RO**2-r**2)
def drop_on_cup(p,neck=1.):
    q=p.copy();q[:,1]+=under(q[:,0])*(1.)-.0015*0;return q
def cup(S,lev,y0=0.,x=0.,z=0.,film=1.,drop=None,ext=None,bottom=None,filmOut=1.,wet_in=True):
    """lev = liquid level inside (cm above cup base, None=empty); ext = outside pool level relative to cup base (None = above pool)"""
    k=dict(x=x,y=y0,z=z)
    top=HC
    ls=None if lev is None or lev<=CB-RI+.03 else lev
    # inside wall
    inn=np.concatenate([IN_,[[RI,HC]]])
    def split(P,yc):
        """split polyline at height yc (monotonic y)"""
        i=np.searchsorted(P[:,1],yc);i=min(max(i,1),len(P)-1);a,b=P[i-1],P[i];u=(yc-a[1])/(b[1]-a[1]+1e-12);m=a+(b-a)*u
        return np.concatenate([P[:i],[m]]),np.concatenate([[m],P[i:]])
    sin=HC-(ls or .08)
    if ls:
        rl=RI if ls>CB else np.sqrt(max(RI**2-(ls-CB)**2,1e-4));rise=.066*min(1,rl/.15);yc=min(ls+rise,HC-.001)
        rc=RI if yc>CB else np.sqrt(max(RI**2-(yc-CB)**2,1e-4));lo,hi=split(inn,yc)
        S.add(prof(lo,HE,GL,side=-1),**k)            # travelling up inner wall: normal to axis => side -1
        u=np.array([0,.4,.6,.75,.85,.92,.97,1.])*rc;yy=ls+rise*np.exp(-(rc-u)/.05);yy[-1]=yc
        S.add(prof(np.stack([u,yy],1),VAC,HE,mat=7,side=-1),**k)
        s0=0.;S.add(prof(hi,VAC,GL,side=-1,film=film,s0=s0),**k);s1=HC-yc
    else:
        S.add(prof(inn,VAC,GL,side=-1,film=film),**k);s1=HC
    S.add(prof(RIM[::-1],VAC,GL,side=-1,film=film,s0=s1),**k);s2=s1+.126
    out=np.concatenate([OUT_,[[RO,HC]]]) # bottom->top
    # path length for outside grows downwards: s = s2 + (HC - y..)
    if ext is not None and ext>0:
        rise=.05;yc=ext;lo,hi=split(out,yc);S.add(prof(lo,HE,GL,side=1),**k)
        o=prof(hi[::-1],VAC,GL,side=-1,film=film*filmOut,s0=s2);S.add(o,**k)
    else:
        o=out[::-1]
        if drop is not None:
            r=np.interp(np.linspace(0,1,2),[0,1],[0,1]);rc=drop[-1,0];yc=under(rc)
            i=np.where(OUT_[:,0]>rc)[0][0];lo=np.concatenate([OUT_[:i],[[rc,yc]]]);hi=np.concatenate([[[rc,yc]],OUT_[i:],[[RO,HC]]])
            S.add(prof(lo,3,GL,side=1),**k);S.add(prof(hi[::-1],VAC,GL,side=-1,film=film*filmOut,s0=s2),**k)
            S.add(prof(drop,VAC,3,side=1),**k,chunk=8)
        else: S.add(prof(o,VAC,GL,side=-1,film=film*filmOut,s0=s2),**k)
def freedrop(S,y,r=.079,x=0,osc=0.):
    a=np.linspace(-np.pi/2,np.pi/2,15);p=np.stack([r*(1-.5*osc)*np.cos(a),r*(1+osc)*np.sin(a)],1);p[0,0]=p[-1,0]=0;S.add(prof(p,VAC,3,side=1),x=x,y=y)
def pool(S,y,R=3.3,hole=0.,cx=0.,rip=True,wallcup=None):
    S.add(prof([[hole,y],[R,y]],VAC,HE,mat=7,side=-1,smooth=False))
def light(c,u,v,e,vis=0): return [*c,*u,*v,*e,vis]
def cam(pos,tgt,fov,ap=0.,foc=None,clamp=10,roll=0):
    p=np.array(pos,float);f=np.array(tgt,float)-p;dist=np.linalg.norm(f);f/=dist;r=np.cross(f,(0,1,0));r/=np.linalg.norm(r);u=np.cross(r,f)
    return np.array([*p,*r,*u,*f,1/np.tan(np.radians(fov/2)),foc or dist,ap,clamp],'f4')
def proj(c,P,W=1920,H=1080):
    q=np.asarray(P,float)-c[:3];x,y,z=q@c[3:6],q@c[6:9],q@c[9:12];return W/2+x/z*c[12]*H/2,H/2-y/z*c[12]*H/2,z
def par(t=0,filmI=.0,ripA=0.,flowv=1.4,mode=0,bg=1.,x0=0.,rings=(),env=(.004,.007,.014,.010,.018,.034),fc=(.10,.55,1.),heA=(1.1,.30,.07),heE=(.003,.022,.042),heN=1.09):
    rt=np.zeros(8);
    for i,(a,b) in enumerate(list(rings)[-4:]): rt[2*i]=a;rt[2*i+1]=b
    return np.array([t,filmI,0,ripA,*fc,*env,1,1.47,heN,1.22, 0,0,0,.05,.015,.03,*heA,.8,.2,.05, 0,0,0,0,0,0,*heE,.05,.30,.52,flowv,mode,x0,bg,*rt],'f4')
def _a(x,n): a=np.array(x,'f4').reshape(-1,n) if len(x) else np.zeros((1,n),'f4');return np.ascontiguousarray(a),len(x)
def render(c,S,lights,P,spp=4,seed=0,W=1600,H=900,dn=True):
    s=np.ascontiguousarray(np.concatenate(S.S)) if S.S else np.zeros((1,18),'f4');g,ng=_a(S.G,10);sp,ns=_a(S.sp,11);b,nb=_a(S.bx,20);cy,nc=_a(S.cy,12);l,nl=_a(lights,13)
    o=np.zeros((H,W,3),'f4');a=o.copy();n=o.copy();_l.render(W,H,spp,seed+1,c,s,S.n,g,ng,sp,ns,b,nb,cy,nc,l,nl,P,o,a,n);return denoise(o,a,n) if dn else o
