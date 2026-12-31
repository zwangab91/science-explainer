import sys;sys.path.insert(0,'/root/bh/src')
from eng import *;import time
o=np.zeros((1440,2560,4),np.float32)
for r in(14,5):
    q=dict(D);q.update(W=2560,H=1440,r=r,fov=1.5);
    for ss,st in((1,0),(3,0),(3,60)):
        q.update(ss=ss,star=st);p=P(**q);t=time.time();lib.render(C.byref(p),fp(o));print(r,ss,st,round(time.time()-t,2))
t=time.time();postp(o);print('post',time.time()-t)
