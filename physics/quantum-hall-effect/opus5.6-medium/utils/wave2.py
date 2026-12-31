# 2-D Schrodinger equation in a magnetic field on a grid (Peierls), Chebyshev time steps. units: l=1, wc=1, hbar=1 (m=1)
import numpy as np,numba as nb,sys,time
from scipy.special import jv
A=.125;NX,NY=640,144;hop=.5/A**2;x=(np.arange(NX)+.5)*A;y=(np.arange(NY)+1)*A;Lx,Ly=NX*A,(NY+1)*A
B=1. if sys.argv[1] in 'BC' else 0.
# Landau gauge A=(-+ y,0): H=.5(p_x + s*y)^2+.5 p_y^2 ; near edge (y=0) must run to +x
S=1.*B
phx=np.exp(-1j*S*y*A)   # hop x->x+1 : psi(x+A) e^{-i..}
FL=[(27.,1.2,2.6),(44.,2.2,2.2),(56.,.6,1.9)] if B else [(27.,9.2,2.9),(31.,3.6,1.9)]
if sys.argv[1]=='C': FL=[]
X,Y=np.meshgrid(x,y,indexing='ij');V=np.zeros((NX,NY))
for a,b,r in FL: V=np.maximum(V,8./(1+np.exp((np.hypot(X-a,Y-b)-r)/.12)))
ab=np.where(X<6,(6-X)/6,0)+np.where(X>Lx-6,(X-Lx+6)/6,0);damp=np.exp(-.6*ab**2*.1)
@nb.njit(parallel=False,fastmath=True)
def Hm(p,o,V,ph,hop,c,h):
    n,m=p.shape
    for i in range(n):
        for j in range(m):
            s=0j
            if i>0: s+=p[i-1,j]*ph[j]
            if i<n-1: s+=p[i+1,j]*np.conj(ph[j])
            if j>0: s+=p[i,j-1]
            if j<m-1: s+=p[i,j+1]
            o[i,j]=((4*hop+V[i,j]-c)*p[i,j]-hop*s)/h
# edge branch
def branch(k):
    H=np.diag(hop*2+hop*(2-2*np.cos(k*A+0*y+S*y*A)))-hop*(np.eye(NY,k=1)+np.eye(NY,k=-1));return np.linalg.eigh(H)
sg=4.;x0=13.
if B:
    ks=np.linspace(-20,9,140);E=np.array([branch(k)[0][:2] for k in ks]);dE=np.gradient(E[:,0],ks)
    cand=np.where((abs(E[:,0]-1.05)<.12)&(dE>0))[0];k0=ks[cand[np.argmin(abs(E[cand,0]-1.05))]];print('k0',k0,'v',np.interp(k0,ks,dE))
    q=k0+np.linspace(-1,1,41)*3.2/sg/2;psi=np.zeros((NX,NY),complex);ref=None
    for k in q:
        e,u=branch(k);f=u[:,0]*np.sign(u[np.argmax(abs(u[:,0])),0]);psi+=np.exp(-(k-k0)**2*sg**2)*np.exp(1j*k*(x-x0))[:,None]*f
else:
    k0=1.45;psi=np.exp(-(x-x0)**2/4/3.**2+1j*k0*x)[:,None]*np.exp(-(y-Ly/2)**2/4/2.6**2)+0j
psi/=np.sqrt((abs(psi)**2).sum())*A
emax=8*hop+8.;c=emax/2;h=emax/2*1.01
dt=.25;tau=h*dt;M=int(tau+12+3*tau**.4);co=[(2-(m==0))*(-1j)**m*jv(m,tau) for m in range(M)]
T=float(sys.argv[2]);out=[];t0=time.time();e0=None;a=np.empty_like(psi);b=np.empty_like(psi)
yf=Y<Ly/2
for s in range(int(T/dt)+1):
    if s%2==0: d=abs(psi)**2;out.append(d.reshape(NX//2,2,NY//2,2).mean((1,3)).astype('f4'))
    p0=psi.copy();Hm(p0,a,V,phx,hop,c,h);p1=a.copy();r=co[0]*p0+co[1]*p1
    for m in range(2,M): Hm(p1,b,V,phx,hop,c,h);p2=2*b-p0;p0=p1;p1=p2;r+=co[m]*p1
    psi=r*np.exp(-1j*c*dt)*damp
    if s%80==0: d=abs(psi)**2*A*A;print(round(s*dt,1),'norm',round(d.sum(),4),'<x>',round((d*X).sum()/d.sum(),1),'behind first flaw',round(d[X<22].sum(),4),'far half',round(d[~yf].sum(),5),round(time.time()-t0),flush=True)
np.savez_compressed(f'cache/wave_{sys.argv[1]}.npz',d=np.array(out,'f2')/max(o.max() for o in out),V=V[::2,::2].astype('f2'))
