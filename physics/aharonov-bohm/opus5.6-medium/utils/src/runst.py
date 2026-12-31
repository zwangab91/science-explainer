import sim,numpy as np
from sim import *
import time
# warm-started sweep: alpha 0 -> 1 in steps of .1
dtN=int(1.35*nz/np.sin(k)/dt)
b=np.load('cache/st_0.000.npy').astype('c8');a=(b*np.exp(1j*w*dt)).astype('c8');js=int((-1.0-Z0)*S);prof=np.exp(-(X/3.2)**8).astype('f4');src=2*dt*np.sin(k)*prof;n=0;g=np.arctan2(X,CZ+1.0)
for al in [.1,.2,.3,.4,.5,.7]:
    t0=time.time();ux,uz=links(al);sr=(src*np.exp(1j*al*g)).astype('c8')
    for _ in range(dtN*1):
        step(a,b,ux,uz,free,dmp,dt);r=1.;ph=np.exp(-1j*w*n*dt)
        a[js]+=sr*r*ph;a[js-1]-=sr*r*ph*np.exp(1j*k);a,b=b,a;n+=1
    np.save(f'cache/st_{al:.3f}.npy',b*np.exp(1j*w*(n-1)*dt));print(al,time.time()-t0,flush=True)
