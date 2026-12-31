# hard speck finder: pixels differing strongly from BOTH neighbours, where neighbours agree
# run from src/ : python checks/spk.py
import numpy as np,sys;from PIL import Image
from concurrent.futures import ProcessPoolExecutor as X
def ld(i):
    m=Image.open(f'fr/{i:06d}.jpg');m.draft('L',(960,540));return np.asarray(m.convert('L'),np.int16)
def job(r):
    o=[];a,b=ld(r[0]-1),ld(r[0])
    for i in r:
        c=ld(i+1);d=np.minimum(b-a,b-c);q=(d>40)&(abs(a-c)<8);n=int(q.sum())
        if n>=6:
            y,x=np.where(q);o.append((i,n,int(np.median(x))*2,int(np.median(y))*2,int(x.std()+y.std())))
        a,b=b,c
    return o
if __name__=='__main__':
    R=range(1,5752);C=[R[k:k+180] for k in range(0,len(R),180)]
    with X(4) as e:
        for o in e.map(job,C):
            for z in o:print(*z)
