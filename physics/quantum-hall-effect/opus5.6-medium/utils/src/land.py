# the dirty chip as a landscape: random smooth hills and hollows + walls. electrons drift along contours, v = z x grad V (sign: field down)
import numpy as np
from scipy.ndimage import gaussian_filter,label,map_coordinates
A=.125;NX,NY=640,144;Lx,Ly=NX*A,NY*A
rg=np.random.default_rng(12);S=8/A/4  # corr length about 2 l
n=gaussian_filter(rg.standard_normal((NX,NY+160)),1.9/A,mode=('wrap','reflect'))[:,80:-80];n-=n.mean();n/=n.std()
y=(np.arange(NY)+.5)*A;w=np.maximum(np.maximum(3.0-y,y-(Ly-3.0)),0)/3.0
WALL=2.6*w**2
V=.17*n*np.clip(1-w*1.2,0,1)[None]+WALL[None]      # in units of the level spacing
def comp(E,k=0):
    """does the filled region (V<E) reach along the whole chip?"""
    m=V<E;l,_=label(m);a=set(l[0])&set(l[-1]);a.discard(0);m2=V>=E;c,_=label(m2)
    return len(a)>0
if __name__=='__main__':
    for E in np.arange(-.4,.4,.04): print(round(E,2),comp(E),round((V[:,30:-30]<E).mean(),2))
    np.save('cache/V.npy',V.astype('f4'))
