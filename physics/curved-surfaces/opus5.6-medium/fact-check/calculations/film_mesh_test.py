"""Tests the film's own sheet code (shell.cpp) on its fan mesh and on a mesh of equal triangles.
Build:  g++ -O3 -march=native -shared -fPIC -o shell.so shell.cpp      Usage:  python film_mesh_test.py shell.so
1. Bending energy on shapes with a known answer.  2. Droop of the same slice on both meshes.
"""
import ctypes as ct, numpy as np, sys
S=ct.CDLL(sys.argv[1]);P=lambda a:a.ctypes.data_as(ct.c_void_p);D=ct.c_double
R=.23;TH=np.radians(22.5);h=.005;E=1.1e6;rho=3.4
def fan(N=36):
    pts=[];idx={}
    for i in range(N+1):
        for j in range(i+1):
            th=TH*(2*j/i-1) if i else 0;r=R*i/N;idx[i,j]=len(pts);pts.append((R-r*np.cos(th),r*np.sin(th)))
    t=[]
    for i in range(N):
        for j in range(i+1):
            t.append((idx[i,j],idx[i+1,j],idx[i+1,j+1]))
            if j<i:t.append((idx[i,j],idx[i+1,j+1],idx[i,j+1]))
    return np.array(pts),np.array(t,np.int32)
def equi(a):
    b=a*np.sqrt(3)/2;nx=int(R/b)+2;nz=int(.1/a)+2;pts=[];idx={}   # rows across, so lattice symmetric about the middle line
    for i in range(nx+1):
        for j in range(-nz,nz+1):idx[i,j]=len(pts);pts.append((i*b,(j+.5*(i%2))*a))
    p=np.array(pts);t=[]
    for i in range(nx):
        for j in range(-nz,nz):
            if i%2==0:t+=[(idx[i,j],idx[i+1,j],idx[i,j+1]),(idx[i,j+1],idx[i+1,j],idx[i+1,j+1])]
            else:t+=[(idx[i,j],idx[i+1,j],idx[i+1,j+1]),(idx[i,j],idx[i+1,j+1],idx[i,j+1])]
    t=np.array(t,np.int32);c=p[t].mean(1);r=np.hypot(c[:,0],c[:,1]);ok=(r<R)&(abs(np.arctan2(c[:,1],c[:,0]))<TH);t=t[ok];u=np.unique(t);m=-np.ones(len(p),int);m[u]=np.arange(len(u));q=p[u].copy();q[:,0]=R-q[:,0];return q,np.ascontiguousarray(m[t],np.int32)
def go(rest,t,nub,K,push,dt):
    n=len(rest);rest=np.ascontiguousarray(rest,float);B=E*h**3/12/(1-nub**2);S.sh_init(n,len(t),P(rest),P(t),D(E*h),D(.3),D(B),D(rho),P(np.ones(n)))
    r=np.hypot(R-rest[:,0],rest[:,1]);f=np.ascontiguousarray(r>=R*34/36-1e-6,np.int32);X=np.zeros((n,3));X[:,0]=rest[:,0];X[:,2]=rest[:,1];st=np.zeros((len(t),4));en=np.zeros(2);z=np.zeros((n,3))
    def curl(k):
        o=np.zeros((n,3));o[:,0]=rest[:,0];o[:,2]=np.sin(k*rest[:,1])/k;o[:,1]=(1-np.cos(k*rest[:,1]))/k;return o
    def run(X1,g,T,damp,ext):S.sh_run(P(X),P(f),P(X.copy()),P(X1),P(ext),D(g),D(damp),D(1e-5),D(dt),int(T/dt),P(st),P(en))
    for u in np.linspace(0,1,11)[1:]:
        X1=np.where(f[:,None]>0,curl(.01+K*u),X).copy();run(X1,0,.05,6,z)
    run(X.copy(),9.81,2.5,8,z);a=[X[np.argmax(rest[:,0]),1]*100]
    if push:
        g=np.exp(-((rest[:,0]-(R-.035))**2+rest[:,1]**2)/.012**2);ext=z.copy();ext[:,1]=-push*g/g.sum();run(X.copy(),9.81,2.5,8,ext);a.append(X[np.argmax(rest[:,0]),1]*100)
    return np.round(a,2)
ar=lambda r,t:.5*abs((r[t[:,1],0]-r[t[:,0],0])*(r[t[:,2],1]-r[t[:,0],1])-(r[t[:,2],0]-r[t[:,0],0])*(r[t[:,1],1]-r[t[:,0],1])).sum()
print("== Bending energy divided by the exact value for a sheet with Poisson ratio 0.3 (should be 1)")
for nm,(r,t),nub in (("fan mesh of the film",fan(36),.3),("fan mesh, twice as fine",fan(72),.3),("equal triangles, 3 mm",equi(.003),.3)):
    B=E*h**3/12/(1-nub**2);A=ar(r,t);n=len(r);r=np.ascontiguousarray(r);S.sh_init(n,len(t),P(r),P(t),D(E*h),D(.3),D(B),D(rho),P(np.ones(n)));k=.25;o=[];x,z=r[:,0]-.1,r[:,1]
    for s,y,c in (("along",x*x,.5),("across",z*z,.5),("saddle",x*x-z*z,1-nub),("bowl",x*x+z*z,1+nub)):
        X=np.stack([r[:,0],k*y/2,r[:,1]],1).copy();en=np.zeros(2);st=np.zeros((len(t),4));zz=np.zeros((n,3));S.sh_run(P(X),P(np.ones(n,np.int32)),P(X.copy()),P(X.copy()),P(zz),D(0),D(0),D(0),D(1e-7),1,P(st),P(en));o.append((s,en[0]/(c*B*k*k*A)))
    sd,bw=o[2][1]*(1-nub),o[3][1]*(1+nub);print("  %-24s"%nm,"  ".join("%s %.2f"%q for q in o),"  effective Poisson ratio %.2f"%((bw-sd)/(bw+sd)))
print("== Tip height in cm: flat, curled 8 per metre, curled and pushed with 0.13 N",flush=True)
for nm,(r,t),nb in (("fan mesh of the film",fan(),.3),("equal triangles, 6 mm",equi(.006),1/3)):
    print("  %-24s"%nm,go(r,t,nb,0,0,2.5e-5),go(r,t,nb,8.,.13,2.5e-5),flush=True)
