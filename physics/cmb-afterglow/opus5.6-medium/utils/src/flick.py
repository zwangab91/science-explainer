import cv2,numpy as np
from multiprocessing import Pool
def f(s):
    o=[];p=[cv2.imread(f'fr/{s*30+k:06d}.jpg',cv2.IMREAD_REDUCED_COLOR_4).astype('f4') for k in range(5) if s*30+k<7272]
    return s,np.mean([abs(p[i+1]-p[i]).mean() for i in range(len(p)-1)]) if len(p)>1 else 0
if __name__=='__main__':
    r=Pool(4).map(f,range(243));print([(s,round(float(d),1)) for s,d in r if d>4])
