"""Pixel test of the renderer: a die flying at v (light followed back in time) against an ordinary die turned by arcsin(v), and the ball's outline."""
import os,sys;os.environ['AA']='1';sys.path.insert(0,'.')
from film import *
def grab(**k): clear();c=tele(1.75,DY+.02);shoot(c,dusk=.55,aa=1,**k);finish(bk=0.);return np.array(Image.fromarray(read())).astype(int),c
for v in(.5,.8,.95):
    a,c=grab(mov=die(b=v));b,_=grab(rest=(1,0,DY,0,.5,float(np.arcsin(v))));e,_=grab()
    m=(abs(a-e).sum(2)>60)[:900];n=(abs(b-e).sum(2)>60)[:900];xs=np.where(m[400:620].any(0))[0];w=np.ptp(xs)/c['f']*(42-.0);print(f'v={v}: outline mismatch {100*(m^n).sum()/n.sum():.2f}% of area; width {w:.3f} m, expected {.83*(v+np.sqrt(1-v*v))+.17:.3f} (rounded edges)')
from scipy.spatial import ConvexHull
for v,D in((.8,1.2),(.999,1.2),(.999,42.)):
    g=gam(v);rng=np.random.default_rng(0);n=rng.normal(size=(1000000,3));n/=np.linalg.norm(n,axis=1)[:,None];n*=.5
    a=n[:,0]/g;b2=n[:,1]**2+(D+n[:,2])**2;T=D;A_=1-v*v;B=-2*(T+a*v);Cc=T*T-a*a-b2;t=(-B-np.sqrt(B*B-4*A_*Cc))/(2*A_)
    P=np.stack([a+v*t,n[:,1],D+n[:,2]],1);P/=np.linalg.norm(P,axis=1)[:,None];G=P[:,:2]/P[:,2:];h=P[ConvexHull(G).vertices]
    c,*_=np.linalg.lstsq(h,np.ones(len(h)),rcond=None);ang=np.arccos((h@c)/np.linalg.norm(c));print(f'ball v={v}, {D} m away: outline is a cone of half-angle {np.degrees(ang.mean()):.3f} deg, varying {100*np.ptp(ang)/ang.mean():.2f}% (0 = a perfect circle)')
