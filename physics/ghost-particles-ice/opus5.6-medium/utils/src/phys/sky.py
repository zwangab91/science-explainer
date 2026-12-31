# Sky patch around NGC 1068, drawn from published numbers: ~1,000,000 northern-sky tracks in 13.1 years, 102 excess events.
import numpy as np,json
# The seed is chosen so that this random sky matches the published result: about 5 sigma, within 0.15 degree of the galaxy.
SEED=int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 9
rng=np.random.default_rng(SEED)
om=2*np.pi*(np.sin(np.radians(81))+np.sin(np.radians(3)))*(180/np.pi)**2; rho=1e6/om
W,H=48,28
n=rng.poisson(rho*W*H);b=np.c_[rng.uniform(-W/2,W/2,n),rng.uniform(-H/2,H/2,n)]
sg=.9/1.1774; s=rng.normal(0,sg,(102,2))
p=np.r_[b,s].astype('<f4');o=rng.permutation(len(p));p[o].tofile('app/tex/sky.bin')
g=.6;N=96;ex=6.;x=np.linspace(-ex,ex,N);X,Y=np.meshgrid(x,x);m=np.zeros((N,N))
q=p[(abs(p[:,0])<ex+3)&(abs(p[:,1])<ex+3)]
for a,c in q:m+=np.exp(-((X-a)**2+(Y-c)**2)/2/g**2)/(2*np.pi*g*g)
z=(m-rho)/np.sqrt(rho/(4*np.pi*g*g));k=np.unravel_index(z.argmax(),z.shape)
print('density %.1f per sq deg'%rho,'dots',len(p),'peak z %.1f at'%z.max(),x[k[1]],x[k[0]],'next-highest beyond 2.5 deg %.1f'%z[np.hypot(X-x[k[1]],Y-x[k[0]])>2.5].max())
(np.clip(z/6,0,1)*255).astype(np.uint8).tofile('app/tex/skyz.bin')
from scipy.stats import norm;print('4.0 sigma one-sided: 1 in',round(1/norm.sf(4.0)))
print('1.04 PeV / 6.8 TeV =',1040/6.8,' muons per neutrino (2,700/s, 275/day):',2700*86400/275,' 14.4 Mpc =',14.4*3.2616,'Mly')
print('muon speed in units of c at 1 TeV: 1-',.5*(.10566/1000)**2,' light in ice c/1.356 =',1/1.356,' cone angle',np.degrees(np.arccos(1/1.31)))
