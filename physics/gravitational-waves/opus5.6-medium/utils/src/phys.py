"""Physics used by the film. Units G=c=1, lengths/times in total mass M (65 Suns: 1 M = 96 km = 0.32 ms).
Quasi-circular inspiral from the quadrupole formula (Peters 1964):
  ds/dt = -(64/5) eta / s^3   ->  s(tau) = (256/5 eta tau)^(1/4)
  omega = s^(-3/2)            ->  phase(tau) = -s^(5/2)/(32 eta)
  strain ~ 1/s, ~1/r, angle 2(phi - phase)
Remnant ringdown (l=m=2, spin 0.67): M_f*omega = 0.527 - 0.081 i  (Berti, Cardoso & Will 2006)."""
import numpy as np, math
eta=36*29/65**2; Mf=62/65
def sep(tau): return (256/5*eta*np.maximum(tau,1e-9))**.25
def tau_of(s): return s**4/(256/5*eta)
def phase(tau): return -sep(tau)**2.5/(32*eta)
OQ=.527/Mf/2; TQ=Mf/.081
# continuous orbital phase through merger: Peters rate saturating at half the ringdown frequency
_t=np.concatenate([-np.linspace(6000,30,60000)[:-1],np.linspace(-30,3000,60000)])   # time - merger
_w=np.where(_t<0,((sep(-_t)**-1.5)**-4+OQ**-4)**-.25,OQ); _p=np.concatenate([[0],np.cumsum((_w[1:]+_w[:-1])/2*np.diff(_t))])
_p-=np.interp(0,_t,_p)
def phi(q): return np.interp(q,_t,_p)
def amp(q):     # strain amplitude (1 at peak): 1/s in the inspiral, exponential ringdown
    s=np.maximum(sep(np.maximum(-np.asarray(q,float),0)),2.4); return np.where(np.asarray(q)>0,np.exp(-np.maximum(q,0)/TQ),2.4/s)
# Newtonian hyperbolic fly-by (relative orbit), G=1
class Flyby:
    def __init__(s,rp,vp,e,tp,ang,m1=.6):
        gm=vp*vp*rp/(1+e); s.m1=m1; s.m2=1-m1; x=np.array([rp,0.]);v=np.array([0,vp]); dt=.002; n=16000; X=[x];V=[v]
        a=lambda x:-gm*x/np.linalg.norm(x)**3
        for i in range(n):
            v=v+a(x)*dt/2; x=x+v*dt; v=v+a(x)*dt/2; X.append(x);V.append(v)
        X=np.array(X);V=np.array(V); m=np.array([1,-1]); X=np.concatenate([(X[1:]*m)[::-1],X]); V=np.concatenate([(V[1:]*-m)[::-1],V])
        c,q=math.cos(ang),math.sin(ang); R=np.array([[c,-q],[q,c]]); s.X=X@R.T; s.V=V@R.T; s.t=tp+np.arange(-n,n+1)*dt
        A=-gm*s.X/np.linalg.norm(s.X,axis=1)[:,None]**3; I=lambda i,j:2*s.V[:,i]*s.V[:,j]+s.X[:,i]*A[:,j]+A[:,i]*s.X[:,j]
        s.I=np.stack([I(0,0),I(1,1),I(0,1)]); s.I=s.I-s.I[:,:1]
    def rel(s,t): return np.stack([np.interp(t,s.t,s.X[:,k]) for k in(0,1)],-1),np.stack([np.interp(t,s.t,s.V[:,k]) for k in(0,1)],-1)
    def Idd(s,t): return [np.interp(t,s.t,q) for q in s.I]
