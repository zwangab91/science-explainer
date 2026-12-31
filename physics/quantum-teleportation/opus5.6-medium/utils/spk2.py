# dark one-frame specks
import numpy as np;from concurrent.futures import ProcessPoolExecutor as X
from spk import ld
def job(r):
    o=[];a,b=ld(r[0]-1),ld(r[0])
    for i in r:
        c=ld(i+1);q=(np.minimum(a-b,c-b)>40)&(abs(a-c)<8);n=int(q.sum())
        if n>=6:y,x=np.where(q);o.append((i,n,int(np.median(x))*2,int(np.median(y))*2))
        a,b=b,c
    return o
if __name__=='__main__':
    R=range(1,5752);C=[R[k:k+180] for k in range(0,len(R),180)]
    with X(4) as e:print([z for o in e.map(job,C) for z in o])
