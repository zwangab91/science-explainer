import sys,time,numpy as np
from eng import *
import coins as K
from ptlib import *
def put(a): hdr.write(np.concatenate([a,np.ones(a.shape[:2]+(1,),'f4')],-1)[::-1].astype('f2').tobytes())
w=int(sys.argv[1]);pr=[]
r=np.random.default_rng(3)
if w==0:
    for i,(a,b) in enumerate(((1,1),(0,0),(1,0),(0,1))):
        for j,f in enumerate((a,b)):
            q=[]
            for k in range(4): p,R=K.pose(1.55+k*.01 if i==3 else 9,0 if i!=3 else .1*j+.9,1.,f,(i-1.5)*6.4+(j-.5)*2.7,0,(1,0,.2),3,yaw=.1*(i-j));q.append(K.coin(p,R,j))
            pr.append(q)
    c=cam((0,19,15),(0,.6,0),33,.10)
else:
    for i in range(100):
        p,R=K.pose(9,0,1,r.random()<.5,(i%10-4.5)*2.9,(i//10-4.5)*2.9,(1,0,0),3,yaw=r.uniform(-.3,.3));pr.append([K.coin(p,R,i%2)]*4)
    c=cam((0,40,17),(0,0,.6),41,.05)
pr=np.array(pr).transpose(1,0,2);t=time.time();a=render(c,pr,K.LI,[],K.ENV,8,4);print(time.time()-t)
put(a);finish(0,1.15);Image.fromarray(read()).save(f'out/coin{w}.jpg')
