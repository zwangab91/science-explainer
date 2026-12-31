import sys; from film import *
import time
for a in sys.argv[2:]:
    q=time.time(); y=frame(float(a)); cv2.imwrite(f'/tmp/la/pv_{float(a):06.1f}.jpg',(y[...,::-1]*255).astype(np.uint8)); print(a,round(time.time()-q,2))
ims=[cv2.resize(cv2.imread(f'/tmp/la/pv_{float(a):06.1f}.jpg'),(960,540),interpolation=cv2.INTER_AREA) for a in sys.argv[2:]]
if len(ims)%2: ims.append(ims[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]))
