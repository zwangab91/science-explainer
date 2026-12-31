import sys,time
import film as X,scenes as S
from PIL import Image
import numpy as np
X.load();X.pickl();ims=[]
for t in map(float,sys.argv[2:]):
    t0=time.time();S.frame(t);a=X.read();ims.append(np.array(Image.fromarray(a).resize((960,540),3)));print(t,'W=%.2e'%X.Wt(t),round(time.time()-t0,2),'s',flush=True)
n=2 if len(ims)<9 else 3;ims+=[ims[0]*0]*(-len(ims)%n);im=Image.fromarray(np.concatenate([np.concatenate(ims[i:i+n],1) for i in range(0,len(ims),n)]))
if n==3: im=im.resize((im.width*2//3,im.height*2//3),3)
im.save(sys.argv[1])
