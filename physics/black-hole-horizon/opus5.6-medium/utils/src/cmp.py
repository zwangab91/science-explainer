import sys;sys.path.insert(0,'/root/bh/src')
import time,ctypes as C,eng,numpy as np
from eng import *
new=eng.lib;old=C.CDLL('/tmp/old.so')
old.set_tex(fp(_k0:=eng._k[0]),4096,2048,fp(eng._k[1]),eng._k[1].shape[1],eng._k[1].shape[0]);old.set_stars(dp(eng._k[2]),len(eng._k[2]));old.set_disc(fp(eng._k[3]));old.set_bb(fp(eng._k[4]));m=eng.skyrot(1,2,3);old.set_skyrot(dp(m))
for r in(62,30,10):
    o=[]
    for l in(old,new):
        eng.lib=l;t=time.time();o.append(raw(W=1280,H=720,ss=2,r=r,rain=int(r!=30),lat=.15,t=50));print(r,round(time.time()-t,2),end=' ')
    a,b=[tone(x) for x in o];print('mean diff',abs(a-b).mean(),'p99.9',np.quantile(abs(a-b),.999))
