"""Electron wave through two openings, past an impenetrable shielded coil carrying flux alpha (in units h/e).
i dpsi/dt = 1/2 (-i grad - qA)^2 psi, Peierls links, leapfrog, h=1 cell. Coulomb gauge A = Phi/(2 pi r) phi-hat."""
import numpy as np,numba as nb,sys
P=16                       # cells per wavelength
LAM=.2                     # wavelength in film units
S=P/LAM                    # cells per film unit = 80
XH=6.4;Z0=-2.0;Z1=10.2
nx=int(2*XH*S);nz=int((Z1-Z0)*S)
X=(np.arange(nx)+.5)/S-XH;Z=(np.arange(nz)+.5)/S+Z0
D=1.2;WS=.42;CZ=.95;CR=.55  # opening centres +-D, width, coil centre, shield radius
k=2*np.pi/P;w=2-2*np.cos(k)  # lattice dispersion /1: E = (1-cos k) for 1/2 laplacian
w=1-np.cos(k)
def links(al):
    # link phase = alpha * change of polar angle around coil (exact line integral of A)
    ax=X[None,:];az=(Z-CZ)[:,None];h=.5/S
    def ang(x0,z0,x1,z1): return np.arctan2(x0*z1-z0*x1,x0*x1+z0*z1)
    tx=ang(ax,az,ax+1/S,az);tz=ang(ax,az,ax,az+1/S)
    return np.exp(-1j*al*tx).astype('c8')*1.,np.exp(-1j*al*tz).astype('c8')*1.
xx,zz=np.meshgrid(X,Z)
solid=((abs(zz)<.10)&~(abs(abs(xx)-D)<WS/2))|(xx**2+(zz-CZ)**2<CR**2)
m=1.6;q=lambda d:np.clip(d/m,0,1)**3
sig=.16*(q(m-(xx+XH))+q(m-(XH-xx))+q(m-(Z1-zz)))+.16*np.clip((Z0+.9-zz)/.9,0,1)**3
free=(~solid).astype('f4')
@nb.njit(parallel=True,fastmath=True)
def step(a,b,ux,uz,free,dmp,dt):
    # a <- a*d - 2i dt H b
    n,m=a.shape
    for i in nb.prange(1,n-1):
        for j in range(1,m-1):
            if free[i,j]==0: continue
            lap=ux[i,j]*b[i,j+1]+np.conj(ux[i,j-1])*b[i,j-1]+uz[i,j]*b[i+1,j]+np.conj(uz[i-1,j])*b[i-1,j]-4*b[i,j]
            d=dmp[i,j]
            a[i,j]=(a[i,j]*(1-d)+1j*dt*lap)/(1+d)
dt=.22;dmp=(sig*dt).astype('f4')
def steady(al,T=None):
    ux,uz=links(al);a=np.zeros((nz,nx),'c8');b=a.copy()
    js=int((-1.0-Z0)*S);prof=np.exp(-(X/3.2)**8).astype('f4')
    T=T or 2.3*nz/np.sin(k);N=int(T/dt)
    src=2*dt*np.sin(k)*prof
    for n in range(N):
        step(a,b,ux,uz,free,dmp,dt);r=min(1,n*dt/300)
        r=r*r*(3-2*r);ph=np.exp(-1j*w*n*dt)
        # one-way source pair
        a[js]+=src*r*ph*(-1j)*(1j);a[js-1]-=src*r*ph*np.exp(1j*k)*(-1j)*(1j)*1.
        a,b=b,a
    return b*np.exp(1j*w*(N-1)*dt)
if __name__=='__main__':
    import time;t=time.time()
    al=float(sys.argv[1]);p=steady(al,float(sys.argv[2]) if len(sys.argv)>2 else None);print(nz,nx,time.time()-t,abs(p).max())
    np.save(f'cache/st_{al:.3f}.npy',p)
