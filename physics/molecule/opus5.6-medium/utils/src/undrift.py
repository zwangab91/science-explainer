# the slab drifts slowly as a whole: keep its centre of mass at (0, 0, 4.56 nm) in every frame
import numpy as np
D=np.load('sim/liquid_ev.npy',mmap_mode='r'); o=np.lib.format.open_memmap('sim/liquid_film.npy','w+',np.float32,D.shape); m=np.array([15.999,1.008,1.008])/18.015
for f in range(len(D)): x=np.asarray(D[f],float); o[f]=x-(m@x.mean(0))+[0,0,4.56]
o.flush()
