# Granulation tile: cells are born, swell, fade at the rim into dark lanes, and die in ~10 min. periodic in space and time.
import numpy as np,numba as nb
from scipy.ndimage import gaussian_filter as gf
rng=np.random.default_rng(3);N=1024;F=96;C=20 # 20 cells across a tile of 26 Mm (1.3 Mm each); 96 frames = 40 min
n=C*C*4;px=rng.random((n,2))*C;birth=rng.random(n)*F;life=F*.30*np.exp(rng.normal(0,.25,n));vel=rng.normal(0,.35,(n,2));wm=rng.uniform(.55,1.25,n);br=rng.normal(0,1,n)
def noise(s,seed):
    r=np.random.default_rng(seed);z=np.stack([gf(r.normal(size=(N,N)),s,mode='wrap') for _ in range(2)]);return z/z.std()
w1=noise(20,1)*.10+noise(8,2)*.06+noise(4,5)*.022
w2=noise(20,3)*.10+noise(8,4)*.06+noise(4,6)*.022
@nb.njit(parallel=True,fastmath=True)
def fr(P,W,B,A,wx,wy):
    out=np.zeros((N,N),np.float32);hh=np.zeros((N,N),np.float32);m=len(P)
    G=64;L=[[ [0] for _ in range(1)] for _ in range(1)]
    for j in nb.prange(N):
        for i in range(N):
            x=i/N*C+wx[j,i];y=j/N*C+wy[j,i];d1=1e9;d2=1e9;k=0;r1=0.
            for q in range(m):
                dx=x-P[q,0];dx-=C*np.round(dx/C)
                if abs(dx)>2.6: continue
                dy=y-P[q,1];dy-=C*np.round(dy/C)
                if abs(dy)>2.6: continue
                r=np.sqrt(dx*dx+dy*dy);d=r-W[q]
                if d<d1: d2=d1;d1=d;k=q;r1=r
                elif d<d2: d2=d
            e=(d2-d1)*.5 # distance to lane
            prof=1-np.exp(-(e/.19)**1.4)
            hole=A[k]*np.exp(-(r1/.30)**2) # old big granules darken in the middle before splitting
            out[j,i]=prof*(1+.16*B[k]-.55*hole);hh[j,i]=e
    return out
tx=noise(3,9)[0]*.5+noise(7,8)[0]*.5;ty=noise(3,10)[0]*.5+noise(7,11)[0]*.5
O=np.zeros((F,N,N),np.float32)
for f in range(F):
    age=((f-birth)%F)/life;al=age<1;a=age[al];s=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
    W=wm[al]*(s(a/.35)*(1-s((a-.75)/.25)))*1.0-.35
    P=(px[al]+vel[al]*(a-.5)[:,None])%C;ph=f/F*2*np.pi;c,s_=np.cos(ph),np.sin(ph)
    z=fr(P,W,br[al],s((a-.45)/.35)*(wm[al]>.95),(w1[0]*c+w2[0]*s_),(w1[1]*c+w2[1]*s_))
    z=z*(1+.10*(tx*np.cos(2*ph)+ty*np.sin(2*ph)))
    z=gf(z,1.1,mode='wrap');O[f]=z
O-=O.mean();O/=O.std();np.save("cache/gran.npy",O.astype("f2"));print(O.min(),O.max())
from PIL import Image
Image.fromarray(np.uint8(np.clip(150+45*np.hstack([O[0],O[20]]).astype('f4'),0,255))).save('cache/gran.png')
