# (free path is set by optical depth along the flight, hence the midpoint l; using l at the start of the step biases the walk by 2x)
# Monte Carlo check of the walk-time formula t=int r/(l c) dr, using Model S l(r) scaled up by 1e9-ish so walks finish
import numpy as np
d=np.load('model.npz');r,l=d['r'],d['l'];R=6.9599e10;ok=r<=.713;r,l=r[ok],l[ok]/R
K=1.2e10;lk=l*K;f=np.trapezoid(r/lk,r);rng=np.random.default_rng(1)
n=2000;p=np.zeros((n,3));t=np.zeros(n);al=np.ones(n,bool);print('max scaled step',lk.max())
while al.any():
    i=np.where(al)[0];q=np.linalg.norm(p[i],axis=1);L=np.interp(q,r,lk);u=rng.normal(size=(len(i),3));u/=np.linalg.norm(u,axis=1)[:,None];E=rng.exponential(1.,len(i));qm=np.linalg.norm(p[i]+u*(E*L*.5)[:,None],axis=1);s=E*np.interp(qm,r,lk);p[i]+=u*s[:,None];t[i]+=s;al[i]=np.linalg.norm(p[i],axis=1)<.713
print('formula',f,'MC',t.mean(),'+-',t.std()/n**.5,' => real years',t.mean()*K*R/2.998e10/3.156e7)
