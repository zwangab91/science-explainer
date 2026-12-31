# all magnetic scenes are solved here. SI inside, centimetres in the saved files
import numpy as np,sys
from scipy.special import lpmv
from scipy.linalg import lu_factor,lu_solve
mu0=4e-7*np.pi;g=9.81
# ---------------------------------------------------- 1. superconducting ball above two current loops (exact series)
def ball(RAT=.25):
    R=.0127;m=.005;loops=[(.0205,-.004),(.0205,-.025)]   # (radius, height below ball centre): GWR: one just below the centre, one ~2.5 cm below
    LM=70
    def expand(I):
        a=np.zeros(LM+1)
        for (rho,z),i in zip(loops,I):
            r0=np.hypot(rho,z);c=z/r0;s=rho/r0
            for l in range(1,LM+1): a[l]+=mu0*i/2*s*lpmv(1,l,c)/(l*(l+1))/r0**l   # A_phi = sum a_l r^l P_l^1, r<r0
        return a
    # force on ball = - force on loops from the ball's screening currents: F_z(loop)= -2 pi rho I B_rho
    def Aimg(a,rho,z):
        r=np.hypot(rho,z);c=z/r;o=np.zeros_like(r)
        for l in range(1,LM+1): o=o-a[l]*R**(2*l+1)/r**(l+1)*lpmv(1,l,c)
        return o
    def force(I):
        a=expand(I);F=0;h=1e-6
        for (rho,z),i in zip(loops,I):
            Brho=-(Aimg(a,np.array(rho),np.array(z+h))-Aimg(a,np.array(rho),np.array(z-h)))/2/h
            Fz_loop=-i*Brho*2*np.pi*rho; F-=Fz_loop
        return F
    I=np.array([RAT,1.]);k=np.sqrt(m*g/force(I));I=I*k
    print('ball: ampere-turns upper %.0f lower %.0f, lift/weight %.3f'%(I[0],I[1],force(I)/(m*g)))
    # stability: move ball up/down 0.5 mm (loops move relatively)
    f0=force(I);b=list(loops)
    for d in(-5e-4,5e-4):
        loops[:]=[(r,z-d) for r,z in b];print('  ball moved %+.1f mm: lift/weight %.3f'%(d*1e3,force(I)/(m*g)))
    loops[:]=b

# ---------------------------------------------------- 2. bar magnet above a lead bowl (boundary elements, B.n=0 on the lead)
def lathe(prof,nth):
    """prof: closed (k,2) polygon in (rho,z), outward normals; returns panel corners"""
    th=np.linspace(0,2*np.pi,nth+1);P=[]
    for (r0,z0),(r1,z1) in zip(prof[:-1],prof[1:]):
        for j in range(nth):
            a,b=th[j],th[j+1];P.append([[r0*np.cos(a),r0*np.sin(a),z0],[r1*np.cos(a),r1*np.sin(a),z1],[r1*np.cos(b),r1*np.sin(b),z1],[r0*np.cos(b),r0*np.sin(b),z0]])
    return np.array(P)
class Bowl:
    def __init__(s,prof,nth):
        P=lathe(prof,nth);s.P=P;s.c=P.mean(1);e1=P[:,2]-P[:,0];e2=P[:,3]-P[:,1];n=np.cross(e2,e1)/2;s.A=np.linalg.norm(n,axis=1);ok=s.A>1e-14;P=P[ok];s.P=P;s.c=s.c[ok];n=n[ok];s.A=s.A[ok];s.n=n/s.A[:,None]
        # 2x2 Gauss points per panel
        gp=.5+np.array([-1,1])/np.sqrt(3)/2;w=[(u,v) for u in gp for v in gp];s.g=np.stack([(1-u)*(1-v)*P[:,0]+u*(1-v)*P[:,1]+u*v*P[:,2]+(1-u)*v*P[:,3] for u,v in w],1)
        d=s.c[:,None,None]-s.g[None];r=np.linalg.norm(d,axis=-1);K=(d*s.n[:,None,None]).sum(-1)/(4*np.pi*r**3);K=(K*s.A[None,:,None]/4).sum(-1);np.fill_diagonal(K,0);K=K/1.
        # diagonal from the solid-angle identity: column sums (area weighted) = -1/2
        col=(K*s.A[:,None]).sum(0)/s.A;np.fill_diagonal(K,-.5-col);K+=np.eye(len(K))
        s.lu=lu_factor(K)
    def solve(s,q,x):
        d=s.c[:,None]-x[None];r=np.linalg.norm(d,axis=-1);Bn=((d*s.n[:,None]).sum(-1)*q/(4*np.pi*r**3)).sum(1);s.s=lu_solve(s.lu,-Bn);return s.s
    def H(s,p,q=None,x=None):
        d=p[:,None,None]-s.g[None];r2=(d*d).sum(-1)+1e-12;o=(d*(s.s[None,:,None]*s.A[None,:,None]/4/(4*np.pi*r2**1.5))[...,None]).sum((1,2))
        if q is not None:
            d=p[:,None]-x[None];r=np.linalg.norm(d,axis=-1);o=o+(d*(q/(4*np.pi*r**3))[...,None]).sum(1)
        return o
def magnet(L,a,M,h,n=3):
    """uniformly magnetised cylinder along x: charge discs at both ends"""
    q=[];x=[]
    for sg in(1,-1):
        for i in range(n):
            r0,r1=a*i/n,a*(i+1)/n;m=max(4,6*i+4)
            for j in range(m):
                t=2*np.pi*(j+.5)/m;r=(r0+r1)/2;q.append(sg*M*np.pi*(r1**2-r0**2)/m);x.append([sg*L/2,r*np.cos(t),h+r*np.sin(t)])
    return np.array(q),np.array(x)
def lift(b,L,a,M,h):
    q,x=magnet(L,a,M,h);b.solve(q,x);return mu0*(q[:,None]*b.H(x)).sum(0)
def cup(ri,ro,H,t,n=1.):
    """cylindrical cup, brim at z=0 (for the check against Osorio et al. 2012)"""
    f=lambda a,b,k:[tuple(np.array(a)*(1-u)+np.array(b)*u) for u in np.linspace(0,1,k,endpoint=False)]
    return np.array(f((1e-6,-H),(ro,-H),7)+f((ro,-H),(ro,0),12)+f((ro,0),(ri,0),2)+f((ri,0),(ri,-H+t),12)+f((ri,-H+t),(1e-6,-H+t),7)+[(1e-6,-H+t)])
def dish(Ri,t,ang,n=15):
    """spherical bowl, inner radius Ri, thickness t, half-angle ang; brim at z=0"""
    z0=Ri*np.cos(ang);u=np.linspace(0,ang,n);o=[((Ri+t)*np.sin(a)+1e-6,z0-(Ri+t)*np.cos(a)) for a in u];i=[(Ri*np.sin(a)+1e-6,z0-Ri*np.cos(a)) for a in u[::-1]];return np.array(o+i),z0
def equil(b,L,a,M,m,hs):
    F=np.array([lift(b,L,a,M,h)[2] for h in hs])/(m*g);k=np.where((F[:-1]>1)&(F[1:]<=1))[0]
    return (hs[k[-1]]+(F[k[-1]]-1)/(F[k[-1]]-F[k[-1]+1])*(hs[1]-hs[0]) if len(k) else np.nan),F
def bowl():
    b=Bowl(cup(.013,.015,.026,.002),28);Br=1.2;h,F=equil(b,.015,.003,Br/mu0,.003,np.linspace(.001,.02,20));print('check: 3 mm x 15 mm magnet, 3 g, over the published lead cup: floats %.2f cm above the brim (published: seen ~1, calculated 0.92 and 0.71)'%(h*100),len(b.A))
    # film: 4 mm radius x 20 mm magnet, 7.5 g/cc, over a lead bowl
    L,a=.020,.003;m=7500*np.pi*a*a*L;pr,z0=dish(.034,.003,1.02);b=Bowl(pr,40);hs=np.linspace(-.008,.024,33);h,F=equil(b,L,a,Br/mu0,m,hs);print('film: magnet %.1f g over bowl radius %.1f cm, floats %.2f cm relative to brim; panels %d'%(m*1e3,.034*np.sin(1.02)*100,h*100,len(b.A)))
    # sideways stability
    q,x=magnet(L,a,Br/mu0,h)
    for ax in(0,1):
        y=x.copy();y[:,ax]+=.002;b.solve(q,y);f=mu0*(q[:,None]*b.H(y)).sum(0);print('  moved 2 mm along',ax,': sideways push/weight %.3f'%(f[ax]/(m*g)))
    # field lines for a set of heights and for no superconductor
    HS=np.array([.060,.048,.038,.030,.024,h+.0035,h]);out=[]
    for hh in HS: out.append(lines(b,L,a,Br/mu0,hh,1.))
    free=[lines(b,L,a,Br/mu0,hh,0.) for hh in np.linspace(h,h-.02,3)]
    # surface current strength K = n x H at rest, on inner face
    q,x=magnet(L,a,Br/mu0,h);b.solve(q,x);Hs=b.H(b.c+b.n*4e-4,q,x);K=np.cross(b.n,Hs);print('  peak skin current %.0f A/cm; peak field at lead %.0f mT (lead critical field at 4.2 K: ~53 mT)'%(np.linalg.norm(K,axis=1).max()/100,np.linalg.norm(Hs,axis=1).max()*mu0*1e3))
    print('  leftover normal field / field:',np.abs((Hs*b.n).sum(1)).max()/np.linalg.norm(Hs,axis=1).max())
    np.savez('cache/bowl.npz',h=h*100,z0=z0*100,HS=HS*100,L=np.array(out)*100,free=np.array(free)*100,c=b.c*100,K=K,n=b.n,hs=hs*100,F=F)
def lines(b,L,a,M,h,on):
    q,x=magnet(L,a,M,h);b.solve(q,x);b.s=b.s*on
    sd=[]
    for r,k in((.35,6),(.75,10),(.98,10)):
        for j in range(k): t=2*np.pi*(j+.5)/k;sd.append([L/2+2e-4,r*a*np.cos(t),h+r*a*np.sin(t)])
    p=np.array(sd);N=260;T=[p.copy()];ds=5e-4;live=np.ones(len(p),bool)
    for i in range(N-1):
        f=lambda z:(lambda v:v/np.linalg.norm(v,axis=1)[:,None])(b.H(z,q,x))
        k1=f(p);k2=f(p+k1*ds/2);st=k2*ds*live[:,None];p=p+st;live&=~((abs(p[:,0])<L/2+1e-4)&(np.hypot(p[:,1],p[:,2]-h)<a*1.05)&(p[:,0]<L/2)&(i>3));T.append(p.copy())
    return np.array(T).transpose(1,0,2)

for r in(-.5,-.2,0,.1,.25,.5):print(r);ball(r)
