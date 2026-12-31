# Checks the double slit on a finer grid (.2 instead of .25). From src/: ../venv/bin/python ../checks/double-slit-finer-grid.py b .04 0 ; compare cache/fluxdx_b_0.04.npy with cache/flux_b_0.04.npy
import numpy as np,sys
from scipy import fft
m,dt,save=sys.argv[1],float(sys.argv[2]),int(sys.argv[3])
NX,NY=1600,960; dx=.2   # hbar=m=1
x=(np.arange(NX)-NX*.40)*dx; y=(np.arange(NY)-NY/2)*dx
X,Y=np.meshgrid(x,y,indexing='xy')
k0=2.6; sx,sy=13.,17.; x0=-58.
psi=np.exp(-((X-x0)/(2*sx))**2-(Y/(2*sy))**2+1j*k0*X).astype(np.complex64)
psi/=np.sqrt((abs(psi)**2).sum()*dx*dx)
KX,KY=np.meshgrid(2*np.pi*np.fft.fftfreq(NX,dx),2*np.pi*np.fft.fftfreq(NY,dx))
T=np.exp(-.5j*dt*(KX**2+KY**2)).astype(np.complex64)
a,w,e=8.,2.2,.12   # slit half-separation, half-width, edge softness
s=lambda u:1/(1+np.exp(-np.clip(u/e,-60,60)))
op=np.zeros_like(Y)
if m in'bu': op=op+s(w-abs(Y-a))
if m in'bl': op=op+s(w-abs(Y+a))
V=30.*s(.7-abs(X))*(1-op)
def edge(d,L): return np.clip(1-d/L,0,1)**2
ab=edge(X-x[0],26)+edge(x[-1]-X,26)+edge(Y-y[0],22)+edge(y[-1]-Y,22)
P=(np.exp(-.5j*dt*V)*np.exp(-.5*dt*ab*1.6)).astype(np.complex64)
xs=108.; ix=np.argmin(abs(x-xs)); flux=np.zeros(NY); fr=[]; n=round(93.3/dt); every=round(.36/dt)
for q in range(n):
    if save and q%every==0: fr.append(psi[::2,::2].copy().view(np.float32).astype(np.float16))
    psi*=P; psi=fft.ifft2(fft.fft2(psi)*T,overwrite_x=True); psi*=P
    j=np.imag(np.conj(psi[:,ix])*(psi[:,ix+1]-psi[:,ix-1]))/(2*dx); flux+=j*dt
np.save(f'cache/fluxdx_{m}_{dt}.npy',np.stack([y,flux])); print(m,dt,flux.sum()*dx,flush=True)
if save: np.save('cache/tdse.npy',np.stack(fr)); np.save('cache/xy.npy',np.array([x[0],y[0],dx*2,xs])); print(len(fr))
