# 2D time-dependent Schroedinger equation, split-step Fourier, double slit. slits: b=both,u=upper,l=lower
import numpy as np,sys
from scipy import fft
m=sys.argv[1]
NX,NY=1280,768; dx=.25   # hbar=m=1
x=(np.arange(NX)-NX*.36)*dx; y=(np.arange(NY)-NY/2)*dx
X,Y=np.meshgrid(x,y)
k0=2.6; sx,sy=13.,17.; x0=-62.
psi=np.exp(-((X-x0)/(2*sx))**2-(Y/(2*sy))**2+1j*k0*X).astype(np.complex64)
psi/=np.sqrt((abs(psi)**2).sum()*dx*dx)
kx=2*np.pi*np.fft.fftfreq(NX,dx);ky=2*np.pi*np.fft.fftfreq(NY,dx)
KX,KY=np.meshgrid(kx,ky)
dt=.06; T=np.exp(-.5j*dt*(KX**2+KY**2)).astype(np.complex64)
a,w=8.,2.6   # half separation, half width
op=np.zeros_like(Y,bool)
if m in'bu': op|=abs(Y-a)<w
if m in'bl': op|=abs(Y+a)<w
wall=(abs(X)<1.2)&~op
V=np.where(wall,30.,0.)
def edge(d,L): return np.clip(1-d/L,0,1)**2
ab=edge(X-x[0],14)+edge(x[-1]-X,30)+edge(Y-y[0],24)+edge(y[-1]-Y,24)
P=(np.exp(-.5j*dt*V)*np.exp(-.5*dt*ab*1.2)).astype(np.complex64)
xs=108.; ix=np.argmin(abs(x-xs)); flux=np.zeros(NY)
fr=[];n=1560
for s in range(n):
    psi*=P; psi=fft.ifft2(fft.fft2(psi)*T,overwrite_x=True); psi*=P
    j=np.imag(np.conj(psi[:,ix])*(psi[:,ix+1]-psi[:,ix-1]))/(2*dx); flux+=j
    if False: fr.append(psi[::2,::2].astype(np.complex64).view(np.float32).astype(np.float16))
np.save(f'cache/chk_{m}.npy',np.stack([y,flux]))
print(m,(abs(psi)**2).sum()*dx*dx,flux.sum()*dt*dx)
if False: np.save('cache/tdse.npy',np.stack(fr)); np.save('cache/xy.npy',np.array([x[0],y[0],dx*2,xs]))
