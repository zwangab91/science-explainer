# E_surface(x) and current for a grid of gate and drain voltages
import numpy as np,sys;from device import *
nm=1e-7;VG=np.array([0,.1,.2,.3,.4,.45,.5,.55,.6,.65,.7,.8]);VDS=[0,.05,.15,.3,.45,.65];k0=int(sys.argv[1])
for iv in range(k0,6,4):
    VD=VDS[iv];d=Dev([(50*nm,150*nm)],200*nm);d.solve([0],0)
    for v in np.arange(.1,VD+.001,.1):d.solve([0],v)
    E=[];I=[]
    for g in VG:d.solve([g],VD);E.append(-d.psi[:,0]);I.append(-d.I)
    np.savez(f'out/tab{iv}.npz',x=d.x/nm,E=np.array(E),I=np.array(I));print(VD,['%.1e'%i for i in I],flush=True)
