# Exactly reversible gas of soft disks: Levesque-Verlet integer leapfrog. x[n+1]=2x[n]-x[n-1]+round(a dt^2)
import numpy as np,numba as nb,sys
ONE=1<<44 # integer units per unit length
@nb.njit
def acc(X,N,d,div,out,W,H):
    k=4000.
    for i in range(N):out[i,0]=0;out[i,1]=0
    r=d/2
    for i in range(N):
        x=X[i,0]/ONE;y=X[i,1]/ONE
        if x<r:out[i,0]+=k*(r-x)
        if x>W-r:out[i,0]-=k*(x-W+r)
        if y<r:out[i,1]+=k*(r-y)
        if y>H-r:out[i,1]-=k*(y-H+r)
        if div and x>W/2-r:out[i,0]-=k*(x-W/2+r)
        for j in range(i):
            dx=(X[i,0]-X[j,0])/ONE;dy=(X[i,1]-X[j,1])/ONE;q=dx*dx+dy*dy
            if q<d*d:
                q=np.sqrt(q);f=k*(d-q)/q;out[i,0]+=f*dx;out[i,1]+=f*dy;out[j,0]-=f*dx;out[j,1]-=f*dy
@nb.njit
def run(X,P,N,d,n,dt,div,every,W,H):
    a=np.zeros((N,2));R=np.zeros((n//every,N,2),np.float32)
    for s in range(n):
        if s%every==0:
            for i in range(N):R[s//every,i,0]=X[i,0]/ONE;R[s//every,i,1]=X[i,1]/ONE
        acc(X,N,d,div,a,W,H)
        for i in range(N):
            for c in range(2):
                nx=2*X[i,c]-P[i,c]+np.int64(np.rint(a[i,c]*dt*dt*ONE));P[i,c]=X[i,c];X[i,c]=nx
    return R
def init(N,d,v,seed,W=2.,H=1.):
    g=np.random.default_rng(seed);x=[]
    while len(x)<N:
        p=g.uniform(d*.55,1-d*.55,2)
        if all(np.hypot(*(p-q))>d*1.02 for q in x):x.append(p)
    u=g.normal(0,1,(N,2));u-=u.mean(0);u*=v/np.sqrt((u**2).sum(1).mean());X=np.rint(np.array(x)*ONE).astype(np.int64);return X,X-np.rint(u*DT*ONE).astype(np.int64)
DT=1/6000.;EV=100 # records at 60 per second
if __name__=='__main__':
    N=100;d=.05;v=.42
    X,P=init(N,d,v,3);pre=run(X,P,N,d,int(4/DT),DT,True,EV,2.,1.)       # settle on the left behind the divider
    X0,P0=X.copy(),P.copy();T=11;n=int(T/DT)
    fwd=run(X,P,N,d,n,DT,False,EV,2.,1.);Xe,Pe=X.copy(),P.copy()
    long=run(X.copy(),P.copy(),N,d,int(25/DT),DT,False,EV,2.,1.)
    Y,Q=Pe.copy(),Xe.copy();back=run(Y,Q,N,d,n,DT,False,EV,2.,1.)
    print('exact return:',(Y==P0).all(),(Q==X0).all(),'left at end',(back[-1,:,0]<1).sum())
    Y,Q=Pe.copy(),Xe.copy();e=int(round(1e-6*d*ONE));i=int(np.argmin(np.abs(Y[:,0]/ONE-1.0)+np.abs(Y[:,1]/ONE-.5)));Y[i,0]+=e;Q[i,0]+=e
    nud=run(Y,Q,N,d,n+int(4/DT),DT,False,EV,2.,1.)
    err=np.sqrt(((nud[:len(back)]-back)**2).sum(2));print('nudged',i,'by',e/ONE/d,'widths; fraction of atoms off by > a radius at t=',[(t,round(float((err[t*60]>d/2).mean()),2)) for t in range(T)])
    L=lambda r:(r[...,0]<1).sum(-1);print('fwd left',L(fwd)[::60]);print('nud left',L(nud)[::60]);print('long min/max',L(long).min(),L(long).max())
    np.savez('gas100.npz',pre=pre[-180:],fwd=fwd,long=long,back=back,nud=nud,err=err,ni=i)
    # four atoms
    best=None
    for s in range(400):
        X,P=init(4,.12,.55,s);r=run(X,P,4,.12,int(16/DT),DT,False,EV,2.,1.);l=L(r);z=l==4
        runs=[k for k in range(1,len(z)) if z[k] and not z[k-1]];lens=[int(np.argmin(np.r_[z[k:],False])) for k in runs]
        ok=[(k/60,q/60) for k,q in zip(runs,lens) if 4.8<k/60<6.6 and .5<q/60<1.8]
        if ok and l[60:240].min()<=1:best=(s,ok,[k/60 for k in runs],r);break
    print('four',best[:3]);np.savez('gas4.npz',r=best[3])
    # long-run check: fraction of time all four on left vs 1/16
    X,P=init(4,.03,.55,1);r=run(X,P,4,.03,int(6000/ .002),.002/1 if False else DT,False,EV,2.,1.);l=L(r);print('fraction all left',(l==4).mean(),'1/16=',1/16)
