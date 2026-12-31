import sys,time,os
os.environ.setdefault('NP','4e6');os.environ.setdefault('ND','300');os.environ['OMP_NUM_THREADS']='1';os.environ['NUMBA_NUM_THREADS']='1'
import numpy as np,cv2
from concurrent.futures import ProcessPoolExecutor as P
def g(a):
    import scenes;t,w,sp=a;s=time.time();o=scenes.frame(t,w,w*9//16,sp);o=(o[...,::-1]*255).astype(np.uint8).copy();cv2.putText(o,f'{t:.1f}',(5,15),0,.45,(255,255,255),1);return o,time.time()-s
if __name__=='__main__':
    out,w,nc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ts=[float(x) for x in sys.argv[4:]]
    if len(ts)==3 and ts[2]<0: ts=list(np.arange(ts[0],ts[1],-ts[2]))
    with P(4) as p:R=list(p.map(g,[(t,w,4) for t in ts]))
    I=[r[0] for r in R];
    while len(I)%nc:I.append(np.zeros_like(I[0]))
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+nc]) for i in range(0,len(I),nc)]));print([round(r[1],1) for r in R])
