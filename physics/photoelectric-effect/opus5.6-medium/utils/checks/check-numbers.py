"""First-principles check: free-electron (three-step) photoemission from sodium, plus energy budgets."""
import numpy as np
h,c,e,kB,me=6.62607015e-34,2.99792458e8,1.602176634e-19,1.380649e-23,9.1093837e-31
phi,Ef,T=2.36,3.24,300; kT=kB*T/e; hc=h*c/e*1e9
print('threshold nm',hc/phi)
def mc(lam,n=4_000_000,seed=1):
    r=np.random.default_rng(seed);E=r.uniform(0,Ef+1,n);w=np.sqrt(E)/(1+np.exp((E-Ef)/kT))
    k=r.random(n)*w.max()<w;E=E[k]+hc/lam;mu=2*r.random(k.sum())-1
    out=(mu>0)&(E*mu**2>Ef+phi);return out.mean(),(E-Ef-phi)[out]
for l in(380,400,450,500,520,524,530,532,700):
    y,K=mc(l);print(l,'nm hf=%.3f'%(hc/l),'Kmax(T=0)=%.3f'%(hc/l-phi),'escape frac %.2e'%y,'99.5pct K',np.round(np.percentile(K,99.5),3) if len(K)>50 else None,'v=%.2e m/s'%np.sqrt(2*max(0,hc/l-phi)*e/me))
fow=lambda m: m*m/2+np.pi**2/6-np.exp(-m) if m>0 else np.exp(m)
print('Fowler ratio red700/blue450 same photon flux %.1e'%(fow((hc/700-phi)/kT)/fow((hc/450-phi)/kT)))
I=1000;f=I/(hc/700*e);n=2.65e28;d=30e-9
print('photons/m2/s at 1000 W/m2 red %.2e'%f,'hits per conduction electron per s, all absorbed in 30 nm: %.1f'%(f/(n*d)))
a0=263*3.93**-2.5;print('hot-electron lifetime at 1.77 eV ~ %.1f fs'%(a0/1.77**2))
