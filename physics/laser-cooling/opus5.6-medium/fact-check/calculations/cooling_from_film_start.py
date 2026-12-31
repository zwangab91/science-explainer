import numpy as np
kB=1.380649e-23;h=6.62607015e-34;m=22.98977*1.66053907e-27;lam=589.158e-9;k=2*np.pi/lam;G=2*np.pi*9.795e6;vr=h/lam/m
r=np.random.default_rng(5);N=1500;s0=.10
e=r.normal(size=(N,3));e/=np.linalg.norm(e,axis=1)[:,None];v=e*r.uniform(3.5,8,N)[:,None];dt=3e-8;o=[];want={19,147,227,336,445,700,1000}
for i in range(int(1.0e-3/dt)+2):
    us=round(i*dt*1e6)
    if us in want: o.append((us,round(m*(v**2).mean()/kB*1e6)));want.discard(us)
    kv=k*v/G;a=r.random((N,3))<s0/2/(1+4*(-.5-kv)**2)*G*dt;b=r.random((N,3))<s0/2/(1+4*(-.5+kv)**2)*G*dt;n=a.sum(1)+b.sum(1)
    q=r.normal(size=(N,3));q/=np.linalg.norm(q,axis=1)[:,None];v+=vr*(a.astype(float)-b)+vr*q*np.sqrt(n)[:,None]
print('own run (us,uK):',o,'rms',np.sqrt((v**2).sum(1).mean()))
