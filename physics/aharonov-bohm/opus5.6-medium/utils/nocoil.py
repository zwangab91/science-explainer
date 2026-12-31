import sim,sys;from sim import *
fr=(~((abs(zz)<.10)&~(abs(abs(xx)-D)<WS/2))).astype('f4');sim.free=fr
import numpy as np
if sys.argv[1]=='s':
    sim.free=fr;p=sim.steady(0.);np.save('cache/st_nc.npy',p)
else:
    s=open('packet.py').read().replace("from sim import *","from sim import *;import sim").replace("al=float(sys.argv[1])","al=0.;free=FR").replace("pk_{al:.2f}","pk_nc");exec(s,{'FR':fr})
