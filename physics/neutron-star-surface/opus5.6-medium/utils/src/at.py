import os,sys;os.environ.setdefault('Q','.5')
from multiprocessing import Pool
from sheet import f
if __name__=='__main__':
    from PIL import Image;import numpy as np
    T=[float(x) for x in sys.argv[2:]]
    with Pool(4) as p:I=p.map(f,T,1)
    if len(I)%2:I.append(I[0]*0)
    Image.fromarray(np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)])).save(sys.argv[1])
