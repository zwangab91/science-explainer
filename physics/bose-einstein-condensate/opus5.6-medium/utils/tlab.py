import time,sys,numpy as np
from eng import *
import lab
def put(a): hdr.write(np.concatenate([a,np.ones(a.shape[:2]+(1,),'f4')],-1)[::-1].astype('f2').tobytes())
A=[(.42,.20,36,26,.16,1.6,0),(.1,.13,15,22,.13,1.8,0),(-.25,.12,20,24,.2,1.3,.07)][int(sys.argv[1])]
t=time.time();a,c=lab.frame(*A,3);print(time.time()-t)
put(a);finish(0,1.);Image.fromarray(read()).save(f'out/lab{sys.argv[1]}.jpg')
