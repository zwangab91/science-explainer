import time
from skin import *
ims=[]
for w,p in((.024,.35),(.019,1),(3e-3,1),(1.5e-4,1),(6e-6,1),(5e-7,1),(5e-8,1),(6e-9,1),(1.2e-9,1)):
    t=time.time();im=skinframe(w,.2,1.,p,hi=False);t2=time.time()-t
    o=finish(im,1);scalebar(o,w,1);print(w,round(t2,2),round(time.time()-t,2));ims.append(cv2.resize(o,(960,540),interpolation=cv2.INTER_AREA))
g=np.vstack([np.hstack(ims[i:i+3]) for i in(0,3,6)])
cv2.imwrite('out/t1.jpg',(g[...,::-1].clip(0,1)*255).astype(np.uint8))
