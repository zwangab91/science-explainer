# volume-keeping shape path: ball -> wobble -> stretched -> necked -> two pieces, then Coulomb flight of the two charges
import numpy as np,numba as nb
from sim import R0
Z=dict(np.load('cache/sim.npz'));x0=Z['fis'][0].astype(float);pr=Z['pr'];grp=Z['grp']
R=np.linalg.norm(x0,axis=1).max()*.93;RA,RB=R*(141/236)**(1/3),R*(92/236)**(1/3)
zz=np.linspace(-26,26,5201);V0=4/3*R**3
def prof(el,w,D):
    a=R*np.exp(el);b=R*np.exp(-el/2);e=np.clip(1-(zz/a)**2,0,None)*b*b
    if w>0:
        cA,cB=-D*92/233,D*141/233;s=np.maximum(np.clip(RA**2-(zz-cA)**2,0,None),np.clip(RB**2-(zz-cB)**2,0,None))
        gap=D-RA-RB;nk=np.clip(1.5-.62*max(gap+1.2,0),0,3)**2*((zz>cA)&(zz<cB));s=np.maximum(s,nk);k=np.exp(-np.linspace(-3,3,61)**2/2);s=np.convolve(s,k/k.sum(),'same');e=(1-w)*e+w*s
    e*=1;v=np.cumsum(e)*(zz[1]-zz[0]);return e*(V0/v[-1])**(1.),v/v[-1]
e0,q0=prof(0,0,1);qz=np.interp(x0[:,2]*.98,zz,q0);qz=np.clip((np.argsort(np.argsort(qz))+.5)/236,0,1)*.5+qz*.5
rr=np.hypot(x0[:,0],x0[:,1]);s0=np.clip(rr/np.sqrt(np.interp(x0[:,2]*.98,zz,e0)+.4),0,1);th=np.arctan2(x0[:,1],x0[:,0])
@nb.njit(cache=True)
def relax(x,it):
    n=len(x)
    for _ in range(it):
        for i in range(n):
            for j in range(i):
                d=x[i]-x[j];r=np.sqrt((d*d).sum())+1e-9
                if r<2*R0*.985: p=d/r*(2*R0*.985-r)*.30;x[i]+=p;x[j]-=p
def shape(el,w,D):
    e,q=prof(el,w,D);z=np.interp(qz,q,zz);r=s0*np.sqrt(np.maximum(np.interp(z,zz,e),0));return np.stack([r*np.cos(th),r*np.sin(th),z],1)
sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
T=[];D=0;V=0;N=600;TS=2.45;cut=None;A=grp==0;B=grp==1
for f in range(N):
    t=f/60
    if cut is None:
        el=.20*np.sin(2*np.pi*t*1.15)*sm(0,.3,t)*(1-sm(1.3,1.7,t))+.42*sm(1.35,1.9,t);w=sm(1.6,2.1,t);Dn=R*1.05+(RA+RB+1.35-R*1.05)*sm(1.5,TS,t)
        V=(Dn-D)*60;D=Dn;x=shape(el,w,D);relax(x,14)
        if t>=TS: cut=f;xc=x.copy();V=2.2;D=x[B].mean(0)[2]-x[A].mean(0)[2];rel={g:xc[grp==g]-xc[grp==g].mean(0) for g in(0,1)};vn=np.array([[6.5,2.,-1.5],[-5.5,4.,1.],[1.5,-6.8,.6]]);xn=xc[141:144].copy()
    else:
        V+=80/D**2/60*1.6;D+=V/60;u=(f-cut)/60;x=xc.copy();osc=.10*np.sin(2*np.pi*u*1.6)*np.exp(-u*1.4)
        for g,m,c in((0,A,-D*92/233),(1,B,D*141/233)):
            r=rel[g];rad=np.linalg.norm(r,axis=1,keepdims=True);tgt=r*np.minimum(1,(RA if g==0 else RB)*1.02/np.maximum(rad,1e-3));k=sm(0,.6,u);x[m]=(r+(tgt-r)*k)*np.array([1-osc,1-osc,1+2*osc])+[0,0,c]
        x[141:144]=xn+vn*u*(1+.0*u)
        y=x[~np.isin(np.arange(236),[141,142,143])].copy();relax(y,10);x[:141]=y[:141];x[144:]=y[141:]
    T.append(x-x[:].mean(0)*0)
Z['fis']=np.array(T,'f4');Z['cutf']=cut;np.savez('cache/fis.npz',**Z);print(cut,RA,RB,R)
