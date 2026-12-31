# Atom motion for the argon and helium jars (illustration, not a quantum simulation).
import numpy as np, numba as nb
def atoms():
    @nb.njit(fastmath=True)
    def step(x,v,site,ks,T,rad,h,noise,s0,dt,eps):
        n=len(x);F=np.zeros_like(x)
        for i in range(n):
            for j in range(i):
                d=x[i]-x[j];r2=(d*d).sum()
                if r2<(2.2*s0)**2:
                    q=(s0*s0/max(r2,.45*s0*s0))**3; f=24*eps*(.5*q*q-.5*q)/max(r2,.02)  # min near s0
                    f=max(-6.,min(f,400.)); F[i]+=f*d;F[j]-=f*d
            F[i]-=ks*(x[i]-site[i])
            r=np.hypot(x[i,0],x[i,2])
            if r>rad: F[i,0]-=200*(r-rad)*x[i,0]/r;F[i,2]-=200*(r-rad)*x[i,2]/r
            if x[i,1]<0:F[i,1]-=200*x[i,1]
            if x[i,1]>h:F[i,1]-=200*(x[i,1]-h)
        g=3.
        v[:]=v*np.exp(-g*dt)+F*dt+np.sqrt(2*g*T*dt)*noise
        x+=v*dt
    a=.5; s=[]
    for i in range(-6,7):
        for j in range(0,12):
            for k in range(-6,7):
                if (i+j+k)%2==0:
                    p=np.array([i*a/2**.5,j*a/2**.5,k*a/2**.5])
                    if np.hypot(p[0],p[2])<1.13 and p[1]<1.95:s.append(p)
    site=np.array(s);n=len(site);print('atoms',n)
    res={}
    for name in('ar','he'):
        rg=np.random.default_rng(3);x=site+rg.normal(size=site.shape)*.03;v=np.zeros_like(x);o=[]
        fr=30*26;sub=8
        for f in range(-150,fr):
            u=np.clip(f/(30*7.),0,1); T=.9*(1-u)**1.5 if name=='ar' else .9*(1-u)**1.5+.22
            ks=0 if (name=='he' or u<.45) else 60*((u-.45)/.55)**1.5
            if f<0:T=1.2
            for _ in range(sub): step(x,v,site,ks,T,1.13,2.1,rg.normal(size=x.shape),a*.95 if name=='ar' else a*.93,1/30/sub,.05)
            if f>=0:o.append(x.astype(np.float32).copy())
        res[name]=np.stack(o)
    np.savez('atoms.npz',**res)
atoms()
