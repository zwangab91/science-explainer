import os,sys;os.environ.setdefault('Q','.3334')
from multiprocessing import Pool
def f(t):
    from film import frame;return frame(t)
if __name__=='__main__':
    from PIL import Image;import numpy as np
    a,b,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]);T=[a+(b-a)*i/(n-1) for i in range(n)]
    with Pool(4) as p:I=p.map(f,T,1)
    c=int(sys.argv[5]) if len(sys.argv)>5 else 3
    while len(I)%c:I.append(I[0]*0)
    Image.fromarray(np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)])).save(sys.argv[4]);print([round(t,1) for t in T])
