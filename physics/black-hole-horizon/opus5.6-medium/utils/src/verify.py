"""Independent check of the renderer. Shares no equations with bh.c: photons are integrated in
Cartesian ingoing Kerr-Schild coordinates with Hamilton's equations (DOP853, rtol 1e-11), and the
observer's frame is built numerically by Gram-Schmidt from the metric."""
import sys;sys.path.insert(0,'/root/bh/src')
import numpy as np,math,ctypes as C
from scipy.integrate import solve_ivp
from eng import lib,P,D,dp,crit
eta=np.diag([-1.,1,1,1])
def parts(x):
    r=np.linalg.norm(x);return r,np.array([1,*(x/r)]),2/r   # l_mu=(1,x/r), f=2M/r
def g(x): r,l,f=parts(x);return eta+f*np.outer(l,l)
def ginv(x): r,l,f=parts(x);k=eta@l;return eta-f*np.outer(k,k)
def rhs(s,y):
    x=y[1:4];p=y[4:];r,l,f=parts(x);k=eta@l;kp=k@p;dx=eta@p-f*k*kp;n=x/r
    # H=.5(p eta p - f (k.p)^2); grad f=-2x/r^3 ; k.p = -p_t + n.p
    gf=-2*n/r**2;gk=(p[1:]-n*(n@p[1:]))/r
    return np.concatenate([dx,[0],.5*gf*kp**2+f*kp*gk])
def frame(x,rain):
    r,l,f=parts(x);G=g(x);n=x/r
    if rain: # u_t=-1 (at rest at infinity), dr/dtau=-sqrt(2/r); solve u^t from u_t=-1
        rd=-math.sqrt(2/r);ut=(-1-f*rd)/(-1+f);
        if abs(f-1)<1e-9:ut=None
        # regular form from normalisation g(u,u)=-1
        a=-1+f;b=2*f*rd;c=rd*rd*(1+f)+1
        ut=(-c/b) if abs(a)<1e-9 else max([z for z in np.roots([a,b,c]).real if z>0],key=lambda z:-abs(-z+f*(z+rd)+1))
        u=np.array([ut,*(rd*n)])
    else:u=np.array([1/math.sqrt(1-f),0,0,0])
    z=np.array([0,0,1.]);nn=z-n*(n@z);nn/=np.linalg.norm(nn);e=np.cross(nn,n) # toward +lon
    B=[u]
    for v in(n,e,nn):
        v=np.array([0,*v]);
        for b in B:v=v-(b@G@v)/(b@G@b)*b
        B.append(v/math.sqrt(v@G@v))
    return B
TPG=lambda tks,r:tks+2*(2*math.sqrt(r/2)-2*math.log(math.sqrt(r/2)+1))
def trace(r,lat,rain,d):
    x=r*np.array([math.cos(lat),0,math.sin(lat)]);u,er,e1,e2=frame(x,rain);G=g(x)
    k=-u+d[0]*er+d[1]*e1+d[2]*e2           # past-directed, toward look direction, unit energy
    p=G@k;y0=np.array([0,*x,*p]);E=p[0]    # E/omega for future photon = +p_t of the reversed one
    far=lambda s,y:np.linalg.norm(y[1:4])-3e4;far.terminal=True
    # reversed rays into the past pile up on the past horizon; stop when affine speed diverges
    stuck=lambda s,y:abs(y[0])-2e5;stuck.terminal=True
    tiny=lambda s,y:np.linalg.norm(y[1:4])-.01;tiny.terminal=True
    pl=lambda s,y:y[3]
    S=solve_ivp(rhs,(0,1e6),y0,method='DOP853',rtol=1e-11,atol=1e-12,events=[far,stuck,tiny,pl],max_step=1e4)
    hits=[]
    for y in S.y_events[3]:
        R=np.linalg.norm(y[1:4])
        if 6<R<26:
            Om=R**-1.5;ut=1/math.sqrt(1-3/R);pp=-y[4:] # future-directed photon
            wem=-(ut*(pp[0]+Om*(y[1]*pp[2]-y[2]*pp[1])));hits.append((R,-(TPG(y[0],R)-TPG(0,r)),1/wem))
    out=len(S.t_events[0])>0;v=S.y[1:4,-1];k=rhs(0,S.y[:,-1])[1:4]
    return out,E,(k/np.linalg.norm(k) if out else None),hits,abs(S.y[4:,-1]@ginv(S.y[1:4,-1])@S.y[4:,-1])
def probe(r,lat,rain,d):
    q=dict(D);q.update(r=r,lat=lat,rain=int(rain),W=4,H=4,ss=1,star=0);p=P(**q);o=np.zeros((4,4,4),np.float32)
    lib.render(C.byref(p),o.ctypes.data_as(C.POINTER(C.c_float)));a=np.zeros(16);d=np.array(d,float);lib.probe(C.byref(p),dp(d),dp(a));return a
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1);mx=dict(dir=0,E=0,disc=0,time=0,g=0);n=bad=nh=0;worst=[]
for r,rain in((45,1),(30,0),(12,1),(7,1),(4,1),(2.3,1),(1.999,1),(1.2,1),(.6,1),(.15,1)):
    lat=.17
    for _ in range(14):
        d=rng.normal(size=3);
        if rng.random()<.6 and r>5:d=np.array([-1,*(rng.normal(size=2)*9/r)])  # aim near the hole
        d/=np.linalg.norm(d);o=probe(r,lat,rain,d);out,E,v,h,null=trace(r,lat,rain,d);n+=1
        if bool(o[0])!=out:
            bad+=1;worst.append((r,'visibility',math.acos(-d[0])-crit(r=r,rain=rain)));continue
        if out:
            B0=np.array([math.cos(lat),0,math.sin(lat)]);E1=np.array([0,1,0]);E2=np.array([-math.sin(lat),0,math.cos(lat)]);ec=d[1]*E1+d[2]*E2;ec/=np.linalg.norm(ec)
            w=B0*math.cos(o[1])+ec*math.sin(o[1]);a=np.arccos(np.clip(w@v,-1,1));mx['dir']=max(mx['dir'],math.degrees(a));mx['E']=max(mx['E'],abs(o[2]*E-1))
        m=int(o[3]);C2=[(o[4+4*i],o[5+4*i],o[7+4*i]) for i in range(min(m,3))];C2=[c for c in C2 if 6.02<c[0]<25.9];h2=[c for c in h if 6.02<c[0]<25.9]
        for a,b in zip(C2,h2):
            nh+=1;(worst.append((r,'t',a[0],a[1],b[1])) if abs(a[1]-b[1])>.2 else 0);mx['disc']=max(mx['disc'],abs(a[0]/b[0]-1));mx['time']=max(mx['time'],abs(a[1]-b[1]));mx['g']=max(mx['g'],abs(a[2]/b[2]-1))
        if len(C2)!=len(h2):worst.append((r,'count',len(C2),len(h2)))
print('rays',n,'visible/dark disagreements',bad,'gas crossings compared',nh);print('max errors: sky direction (deg) %.4f | redshift %.2e | gas radius %.2e | light travel time (M) %.4f | gas redshift %.2e'%tuple(mx.values()));print(worst)
# closed-form check of the dark disc edge: Riazuelo 2018 eq. 61
print('edge vs Riazuelo eq61 (deg):',[(u,round(math.degrees(crit(r=u,rain=1)),3),round(math.degrees(2*math.atan((u-(u-3)*math.sqrt(1+6/u))/(27**.5*(1+math.sqrt(2/u))))),3)) for u in(20,6,2,1,.1,.01)])
