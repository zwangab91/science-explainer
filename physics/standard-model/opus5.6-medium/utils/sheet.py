import sys,time,film as X;from eng import read;from PIL import Image;import numpy as np
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ts=list(map(float,sys.argv[4:]));ims=[]
for t in ts:
    t0=time.time();X.frame(t);ims.append(np.array(Image.fromarray(read()).resize((w,w*9//16),3)));print(t,round(time.time()-t0,2),end=' | ',flush=True)
ims+=[ims[0]*0]*(-len(ims)%c);Image.fromarray(np.concatenate([np.concatenate(ims[i:i+c],1) for i in range(0,len(ims),c)])).save(o,quality=92)
