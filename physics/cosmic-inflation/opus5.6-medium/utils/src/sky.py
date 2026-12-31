# all-sky maps: the thumb-sized patches (the night sky itself is in milkyway.py)
import numpy as np,cv2
from scipy import ndimage as nd
from scipy.spatial import cKDTree
F=['px','nx','py','ny','pz','nz']
def dirs(face,n):
    q=(np.arange(n)+.5)/n*2-1;a,b=np.meshgrid(q,q);o=np.ones_like(a)
    return np.stack({0:(o,-b,-a),1:(-o,-b,a),2:(a,o,b),3:(a,-o,-b),4:(a,-b,o),5:(-a,-b,-o)}[face],-1)
if __name__=='__main__':
    # patches: equal-area Fibonacci points, as many as the calculation gives
    N=9786;k=np.arange(N)+.5;z=1-2*k/N;ph=np.pi*(1+5**.5)*k;P=np.stack([np.sqrt(1-z*z)*np.cos(ph),z,np.sqrt(1-z*z)*np.sin(ph)],1)
    T=cKDTree(P);rng=np.random.default_rng(3);tint=rng.random(N)
    for i in range(6):
        D=dirs(i,1536).reshape(-1,3);D/=np.linalg.norm(D,axis=1,keepdims=True);dd,id=T.query(D,k=2,workers=2)
        a0,a1=[2*np.arcsin(dd[:,j]/2) for j in(0,1)];o=np.stack([tint[id[:,0]],np.degrees(a0),np.degrees(a1-a0)],-1).reshape(1536,1536,3);np.save(f'a/cell{i}.npy',o.astype('f2'))
    nn=T.query(P,k=2)[0][:,1];print('neighbour spacing deg',np.degrees(nn).mean())

