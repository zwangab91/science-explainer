import root
import sys,time,numpy as np,cv2
from multiprocessing import Pool
def one(a):
    from film import frame
    t0=time.time();im=frame(a[0],a[1],a[1]*9//16);return im,time.time()-t0
if __name__=='__main__':
    w=int(sys.argv[2]);cols=int(sys.argv[3]);ts=[float(x) for x in sys.argv[4:]]
    with Pool(4) as p: r=p.map(one,[(t,w) for t in ts],1)
    ims=[cv2.putText(i.copy(),f'{t:.1f}',(6,18),0,.5,(255,255,0),1) for (i,_),t in zip(r,ts)]
    while len(ims)%cols: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[k:k+cols]) for k in range(0,len(ims),cols)])[...,::-1]);print(np.mean([x for _,x in r]))
