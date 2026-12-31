# Quantum eraser from the state |psi> = [A(x)|a> + B(x)|b>]/sqrt2, geometry of Kim et al. 2000
import numpy as np,json
lam,d,a=702.2e-6,0.7,0.3           # mm
u=np.linspace(-1.35,1.35,5401);du=u[1]-u[0]  # u = x*a/(lam f): envelope zero at |u|=1
ph=np.pi*u*d/a;env=np.sinc(u)
A=env*np.exp(1j*ph);B=env*np.exp(-1j*ph)
N=np.sqrt((abs(A)**2+abs(B)**2).sum()*du/2);A/=N;B/=N
# optics as a unitary on the twin: 50/50 at BSA,BSB, then 50/50 at BS (real convention, phase set so D1 is bright at centre)
s=1/np.sqrt(2)
amp=lambda A,B,p:np.array([np.sqrt(p)*(A+B)*s,np.sqrt(p)*(A-B)*s,np.sqrt(1-p)*A,np.sqrt(1-p)*B])*s   # p = share sent to the eraser
P=abs(amp(A,B,.5))**2
print('shares D1..D4',(P.sum(1)*du).round(4))
blur=abs(amp(A,B,0))**2
for p in(0,.25,.5,1): print('eraser share',p,'max change of whole-screen pattern',abs((abs(amp(A,B,p))**2).sum(0)-blur.sum(0)).max())
print('D1+D2 minus D3+D4',abs(P[0]+P[1]-P[2]-P[3]).max(),' overlap <a|b> on screen',abs((A.conj()*B).sum()*du))
print('stripe period in u',a/d,'bright stripes inside envelope',2*d/a)
# time order: Monte Carlo both ways
r=np.random.default_rng(3);n=400000;tot=P.sum(0);cdf=lambda q:np.cumsum(q)/q.sum()
x1=np.interp(r.random(n),cdf(tot),u);w=np.array([np.interp(x1,u,q) for q in P]);w/=w.sum(0);l1=(r.random(n)>np.cumsum(w,0)).sum(0)
l2=r.choice(4,n,p=P.sum(1)/P.sum());x2=np.empty(n)
for k in range(4): m=l2==k;x2[m]=np.interp(r.random(m.sum()),cdf(P[k]),u)
b=np.linspace(-1,1,41);h1,h2=[np.array([np.histogram(x[l==k],b)[0] for k in range(4)]) for x,l in((x1,l1),(x2,l2))]
c=(h1-h2)**2/(h1+h2+1e-9);print('screen-first vs twin-first chi2/dof',c.sum()/(h1+h2>0).sum())
# relativity: Canary scenario II
c0=299792.458;D=144/c0*1e6
for nm,te in(('choice',454),('twin measured',479)): dt=te-5;print(nm,'dt',dt,'us; light needs',round(D,1),'us; order flips above v/c =',round(dt/D,4))
# the film's dots
r=np.random.default_rng(11);n=6400;tot=np.where(abs(u)<1,tot,0);x=np.interp(r.random(n),cdf(tot),u);w=np.array([np.interp(x,u,q) for q in P]);w/=w.sum(0);l=(r.random(n)>np.cumsum(w,0)).sum(0)
y=np.clip(r.normal(0,.42,n),-.97,.97);y=np.where(abs(y)>.96,r.uniform(-.9,.9,n),y)
print('film piles',np.bincount(l))
ce=np.interp(x,u,P[0])/(np.interp(x,u,P[0])+np.interp(x,u,P[1]))
json.dump(dict(x=x.round(4).tolist(),y=y.round(4).tolist(),l=l.tolist(),pe=ce.round(4).tolist(),e=(r.random(n)>ce).astype(int).tolist()),open('web/dots.json','w'))
