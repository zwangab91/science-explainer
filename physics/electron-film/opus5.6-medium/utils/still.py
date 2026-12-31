import sys,time
from concurrent.futures import ProcessPoolExecutor as E
def one(t):
    import film,cv2; s=time.time(); o=film.frame(t); d=time.time()-s
    return t,d,cv2.resize(o,(640,360),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    ts=[float(x) for x in sys.argv[2:]]; import numpy as np,cv2,film; film.frame(ts[0])
    with E(4) as e: r=list(e.map(one,ts))
    for t,d,_ in r: print(t,round(d,2),end=' | ')
    ims=[cv2.putText((o*255).clip(0,255).astype('uint8').copy(),str(t),(6,16),0,.45,(255,255,255),1) for t,d,o in r]
    while len(ims)%4: ims.append(ims[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)])[...,::-1],[1,88])
