import sys;sys.path.insert(0,'/root/bh/src')
import time,math
from eng import *
from multiprocessing import Pool
R=math.radians
T=[dict(r=40,lat=.16,fov=R(60)),dict(r=14,lat=.2,fov=R(90)),dict(r=5,lat=.2,fov=R(100)),dict(r=2,lat=.2,fov=R(100)),dict(r=2,lat=.2,fov=R(100),pitch=R(180)),dict(r=.6,lat=.2,fov=R(110),pitch=R(90)),dict(r=.05,lat=.2,fov=R(110),pitch=R(90)),dict(r=30,lat=.12,fov=R(50),rain=0)]
def f(i):
    t=time.time();a=frame(W=960,H=540,**T[i]);return a,time.time()-t
with Pool(4) as p: o=p.map(f,range(8),1)
print([round(x[1],1) for x in o]);g=np.vstack([np.hstack([o[2*i][0],o[2*i+1][0]]) for i in range(4)]);Image.fromarray(g).save('/root/bh/out/t1.jpg',quality=88)
