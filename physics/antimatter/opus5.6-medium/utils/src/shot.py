import sys,time
import film as X
from eng import *
ims=[]
for t in map(float,sys.argv[2:]):
    t0=time.time();X.frame(t);a=read();ims.append(np.array(Image.fromarray(a).resize((800,450),3)));print(t,round(time.time()-t0,2),end=' ',flush=True)
ims+=[ims[0]*0]*(-len(ims)%2);Image.fromarray(np.concatenate([np.concatenate(ims[i:i+2],1) for i in range(0,len(ims),2)])).save(sys.argv[1]);print()
