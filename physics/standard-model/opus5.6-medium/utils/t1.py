import time;from table import *;from PIL import Image
al=[(k,slot(k),MR) for k in KIND]
o=[]
for a in (dict(pos=(-6,30,52),tgt=(-4,9,-3),fov=38,ms=al),dict(pos=(-20,13,26),tgt=(-15,4,2),fov=30,ms=al[:5],ap=14)):
    t=time.time();table(**a);finish();im=read().copy();print(time.time()-t);o.append(im)
t=time.time();table(**a,aa=1);finish();read();print('aa1',time.time()-t)
Image.fromarray(np.concatenate(o)).save('/tmp/a.png')
