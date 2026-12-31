# 2D Schroedinger equation (hbar=m=1), Strang split-step FFT. Double slit in an absorbing wall. argv: mode(b/u) dt save
import root,numpy as np,sys
from scipy import fft
m,dt,save=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]);W=2
N=1024;h=.0625;x=(np.arange(N)-N//2+.5)*h;z=np.arange(N)*h-26
Z,X=np.meshgrid(z,x,indexing='ij')
k0=2*np.pi/.5;sz,sx,z0=2.6,7.,-13.
psi=(np.exp(-((Z-z0)/(2*sz))**2-(X/(2*sx))**2+1j*k0*Z)).astype(np.complex64);psi/=np.sqrt((abs(psi)**2).sum()*h*h)
K=2*np.pi*np.fft.fftfreq(N,h);KZ,KX=np.meshgrid(K,K,indexing='ij')
T=np.exp(-.5j*dt*(KZ**2+KX**2)).astype(np.complex64)
s=lambda u:1/(1+np.exp(-np.clip(u/.03,-60,60)))
d,w=4.39,1.
op=s(w/2-abs(X-d/2))
if m=='b': op=op+s(w/2-abs(X+d/2))
ins=s(.5-abs(Z))*(1-op)
ramp=np.clip((Z+.5),0,1)
V=-1j*260*ramp**1.5*ins+400*s(.12-abs(Z-.38))*(1-op)
edge=lambda q,L:np.clip(1-q/L,0,1)**2
ab=60*(edge(Z-z[0],5)+edge(z[-1]-Z,3)+edge(X-x[0],5)+edge(x[-1]-X,5))
P=np.exp(-.5j*dt*V-.5*dt*ab).astype(np.complex64)
iz=np.argmin(abs(z-34));flux=np.zeros(N);n=round(5.0/dt);ev=round(.012/dt)
nr=n//ev+1
if save: F=np.lib.format.open_memmap(f'cache/psi_{m}.npy','w+',np.float16,(nr,864,640,2));i0=round((-20+26)/h)
q2=0
for q in range(n):
    if save and q%ev==0: c=psi[i0:i0+864,192:832];F[q2,...,0]=c.real*30;F[q2,...,1]=c.imag*30;q2+=1
    psi*=P;psi=fft.fft2(psi,workers=W,overwrite_x=True);psi*=T;psi=fft.ifft2(psi,workers=W,overwrite_x=True);psi*=P
    flux+=np.imag(np.conj(psi[iz])*(psi[iz+1]-psi[iz-1]))/(2*h)*dt
np.save(f'cache/flux_{m}_{dt}.npy',np.stack([x,flux]));print(m,dt,'through',flux.sum()*h,flush=True)
