# superfluid flow past bumps: Gross-Pitaevskii equation, units hbar=m=mu=1 (sound speed 1). uniform flow enters as a moving frame A(t)
import numpy as np,scipy.fft as F,json,sys
NX,NY,dx=512,256,.45;LX,LY=NX*dx,NY*dx;x=(np.arange(NX)+.5)*dx;y=(np.arange(NY)+.5)*dx;X,Y=np.meshgrid(x,y,indexing='ij')
r=np.random.default_rng(12);B=[(38,20),(62,58),(88,30),(104,72),(128,18),(140,52),(166,34),(170,78),(30,72),(70,86)]
V=np.zeros((NX,NY));
for a,b in B:
    a*=1.25;b*=1.25;ddx=X-a;ddx-=LX*np.round(ddx/LX);ddy=Y-b;ddy-=LY*np.round(ddy/LY);V+=.45*np.exp(-(ddx**2+ddy**2)/2/2.6**2)
kx=2*np.pi*np.fft.fftfreq(NX,dx)[:,None];ky=2*np.pi*np.fft.fftfreq(NY,dx)[None];dt=.05
C={(c['id'],c['i']):(c['t0'],c['t1']) for c in json.load(open('cues.json'))['cues']}
t0=C[('f3',0)][0]-1.;t1=C[('g1',0)][0]+.3;tf=C[('f5',0)][0]-.2;NFR=int((t1-t0)*24)+2;RATE=11. # sim units per second
VS,VF=.20,.92
A=lambda t:VS+(VF-VS)*np.clip((t-(tf-t0))/2.6,0,1)
psi=np.ones((NX,NY),'c8')
E2=np.exp(-.5*(kx**2+ky**2)*dt).astype('c8')
psi=np.sqrt(np.clip(1-V,0,1)).astype('c8')+.01
# ground state with slow flow: imaginary time, momentum VS along x (flow enters as k+A)
Ki=np.exp(-.5*((kx+VS)**2+ky**2-VS**2)*dt).astype('c8')
for i in range(1500):
    h=np.exp(-(V+abs(psi)**2-1)*dt/2).astype('f4');psi*=h;psi=F.ifft2(F.fft2(psi,workers=2)*Ki,workers=2);psi*=np.exp(-(V+abs(psi)**2-1)*dt/2).astype('f4')
gV=np.gradient(V,dx,axis=0)
P=np.stack([r.uniform(0,LX,2600),r.uniform(0,LY,2600)],1);out=[];tr=[];drag=[]
Vf=V.astype('f4');ns=int(round(RATE/24/dt));print('steps/frame',ns,'frames',NFR,flush=True)
def vel(psi,a):
    k=F.fft2(psi,workers=2);gx=F.ifft2(1j*kx*k,workers=2);gy=F.ifft2(1j*ky*k,workers=2);n=abs(psi)**2+.02;return (np.conj(psi)*gx).imag/n+a,(np.conj(psi)*gy).imag/n
from scipy.ndimage import map_coordinates as mc
for f in range(NFR):
    a=A(f/24);K=np.exp(-.5j*((kx+a)**2+ky**2)*dt).astype('c8')
    out.append(np.stack([abs(psi[::2,::2])**2,np.cos(np.angle(psi[::2,::2])),np.sin(np.angle(psi[::2,::2]))]).astype('f2'));tr.append(P.astype('f4').copy())
    drag.append((a,float((abs(psi)**2*gV).sum()*dx*dx)))
    if f%3==0: u,v=vel(psi,a)
    c=[P[:,0]/dx-.5,P[:,1]/dx-.5];w=np.stack([mc(u,c,order=1,mode='wrap'),mc(v,c,order=1,mode='wrap')],1);s=np.hypot(*w.T)[:,None];w*=np.minimum(1,2.5/s);P=(P+w*ns*dt)%[LX,LY]
    for i in range(ns): h=np.exp(-.5j*dt*(Vf+abs(psi)**2-1)).astype('c8');psi=psi*h;psi=F.ifft2(F.fft2(psi,workers=2)*K,workers=2);psi=psi*np.exp(-.5j*dt*(Vf+abs(psi)**2-1)).astype('c8')
    if f%100==0: print(f,a,'push on bumps',drag[-1][1],'min n',float((abs(psi)**2).min()),flush=True)
np.savez('cache/gpe.npz',d=np.array(out),tr=np.array(tr),drag=np.array(drag),B=1.25*np.array(B),L=(LX,LY),t0=t0)
