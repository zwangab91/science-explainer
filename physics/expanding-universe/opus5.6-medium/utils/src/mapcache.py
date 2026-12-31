# picks the galaxies shown on the two maps: two thin slices of the gravity simulation, side by side
import numpy as np
SW,SH=9.6,5.5
_X=np.load('sim/nb_x.npy',mmap_mode='r')[-1][::3].astype('f4')/65535;_D=np.load('sim/nb_d.npy',mmap_mode='r')[-1][::3];_X=_X[_D>.75];np.random.default_rng(5).shuffle(_X)
MP=np.concatenate([_X[(_X[:,2]>.5*i)&(_X[:,2]<.5*i+.10)][:2600,:2]+[i,0] for i in(0,1)])
MP=(MP-np.array([.95,.5]))*np.array([1,1])*11.4;MP=MP[(np.abs(MP[:,0])<SW-.1)&(np.abs(MP[:,1])<SH-.1)]
_k=[]
for p in MP:
    if all((p-o)@(p-o)>.62**2 for o in _k): _k.append(p)
np.save('cache/map.npy',np.array(_k));print(len(_k))
