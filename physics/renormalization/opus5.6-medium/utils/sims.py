import numpy as np,os
from scipy.ndimage import gaussian_filter
class Field:
    """velocity in units of the stream speed on a grid; coordinates in post diameters from the post; time in D/U"""
    def __init__(s,path,U,g=1.,t0=0.,sm=0.,tav=0):
        if not os.path.exists(path):return # fine when everything needed from it is already in cache/
        h=np.fromfile(path,'i4',4);s.nx,s.ny,s.D,ev=map(int,h);n=(np.memmap(path,'f4','r').size-4)//(s.nx*s.ny*3);s.d=np.memmap(path,'f4','r',16,(n,s.ny,s.nx,3));s.n=n;s.U=U;s.dt=ev*U*g/s.D;s.sm=sm;s.tav=tav;s.c={}
        s.sx=14/s.nx;s.sy=7/s.ny
    def fr(s,k):
        k=int(np.clip(k,0,s.n-1))
        if k not in s.c:
            a=np.array(s.d[max(0,k-s.tav):k+s.tav+1].mean(0),dtype='f4')
            if s.sm:a=np.stack([gaussian_filter(a[...,i],s.sm,mode='nearest') for i in range(3)],-1)
            if len(s.c)>8:s.c.pop(next(iter(s.c)))
            s.c[k]=a
        return s.c[k]
    def at(s,t):
        f=t/s.dt;k=int(f);f-=k;return s.fr(k)*(1-f)+s.fr(k+1)*f
    def rho(s,t): a=s.at(t);return (a[...,0]-np.median(a[...,0]))/(s.U**2*3)
    def vel(s,t): return s.at(t)[...,1:]/s.U
    def samp(s,V,P):
        x=np.clip((P[:,0]+3.5)/s.sx-.5,0,s.nx-1.001);y=((P[:,1]+3.5)/s.sy-.5)%s.ny;i=x.astype(int);j=y.astype(int)%s.ny;fx=(x-i)[:,None];fy=(y-np.floor(y))[:,None];J=(j+1)%s.ny
        return (V[j,i]*(1-fx)+V[j,i+1]*fx)*(1-fy)+(V[J,i]*(1-fx)+V[J,i+1]*fx)*fy
