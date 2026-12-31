import numpy as np;from device import *
nm=1e-7;VD=.3;K=[0,.2,.4,.5,.55,.6,.65]
import sys;row=int(sys.argv[1])
d=Dev([(50*nm,150*nm),(190*nm,290*nm)],340*nm,dx=2.5e-7);d.solve([0,0],0)
for v in np.arange(.1,VD+.01,.1):d.solve([0,0],v)
for a in [k for k in K if 0<k<=K[row]]:d.solve([a,0],VD)
E=[];I=[]
for b in K:
    for m in ([b] if b<=.2 else [b-.05,b]):k=d.solve([K[row],m],VD)
    E.append(-d.psi[:,0].copy());I.append(-d.I);print(K[row],b,k,f"{d.I:.2e}",flush=True)
np.savez(f'out/and{row}.npz',x=d.x/nm,K=K,E=np.array(E),I=np.array(I))
