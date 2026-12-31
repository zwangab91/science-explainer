"""Physics for the film. Every on-screen curve and number comes from here. Run directly for the checks."""
import numpy as np
from scipy.optimize import minimize_scalar, brentq
# ---- pond: air/water, metres. firefly F above, fish eye E below, flat surface y=0
c=299792458.; n=1.333
F=np.array([-1.55,1.0]); E=np.array([1.45,-1.25])
def T(x,n=n,F=F,E=E):              # travel time (as optical length, metres) through crossing x
    return np.hypot(x-F[0],F[1])+n*np.hypot(E[0]-x,E[1])
X0=minimize_scalar(T,bounds=(-1.5,1.4),method='bounded',options=dict(xatol=1e-12)).x
# ---- arrows: phase = 2 pi T / lam ; lam enlarged so turning is visible
LAM=0.060
def phase(x,lam=LAM): return 2*np.pi*(T(x)-T(X0))/lam
# ---- lifeguard: sand y>0, sea y<0
VR,VS=5.0,2.0
G=np.array([-17.,12.5]); P=np.array([15.,-12.])
def TL(x): return np.hypot(x-G[0],G[1])/VR+np.hypot(P[0]-x,P[1])/VS
XL=minimize_scalar(TL,bounds=(-17,15),method='bounded',options=dict(xatol=1e-12)).x
XLs=G[0]+(P[0]-G[0])*G[1]/(G[1]-P[1])
# ---- ball
g=9.81; m=0.15; TB=1.2; D=6.0; hbar=1.054571817e-34
HB=g*TB**2/8                       # peak of real arc
def yb(t,k=1.): return k*0.5*g*t*(TB-t)      # k=1 real, k=0 flat, k=2 twice as high
def act(k,N=20001):
    t=np.linspace(0,TB,N); y=yb(t,k); v=k*0.5*g*(TB-2*t); L=0.5*m*((D/TB)**2+v**2)-m*g*y
    return np.trapezoid(L,t), t, np.concatenate([[0],np.cumsum((L[1:]+L[:-1])/2*np.diff(t))])
# ---- mirror: source A, eye B above mirror y=0, reflection point x
A=np.array([-1.0,1.0]); B=np.array([1.0,1.0]); MW=2.6; LM=0.10
def TM(x): return np.hypot(x-A[0],A[1])+np.hypot(x-B[0],B[1])
def mph(x): return 2*np.pi*(TM(x)-TM(0))/LM
if __name__=='__main__':
    s1=(X0-F[0])/np.hypot(X0-F[0],F[1]); s2=(E[0]-X0)/np.hypot(E[0]-X0,E[1])
    print('pond: x*=%.4f  sin1/sin2=%.6f (Snell n=%.3f)'%(X0,s1/s2,n)); xs=F[0]+(E[0]-F[0])*F[1]/(F[1]-E[1])
    print('  straight crossing %.3f, times ns: straight %.4f best %.4f'%(xs,T(xs)/c*1e9,T(X0)/c*1e9),'angles',np.degrees(np.arcsin([s1,s2])))
    k1=(X0-G[0])/np.hypot(X0-G[0],1)
    a=(XL-G[0])/np.hypot(XL-G[0],G[1]); b=(P[0]-XL)/np.hypot(P[0]-XL,P[1])
    print('guard: x*=%.3f T=%.3f s; straight x=%.3f T=%.3f; far x=15 T=%.3f; sin ratio %.5f vs %.5f'%(XL,TL(XL),XLs,TL(XLs),TL(15.),a/b,VR/VS))
    for k in(0,.5,1,1.5,2): print('ball k',k,'peak %.2f m  S=%.4f J s'%(k*HB,act(k)[0]))
    # random wiggles never beat the parabola
    r=np.random.default_rng(0); t=np.linspace(0,TB,4001); w=1e9
    for _ in range(2000):
        q=np.arange(1,7); co=r.normal(0,.4,6)/q; dy=(co[:,None]*np.sin(np.pi*q[:,None]*t/TB)).sum(0); y=yb(t)+dy; v=np.gradient(y,t)
        w=min(w,np.trapezoid(.5*m*((D/TB)**2+v**2)-m*g*y,t))
    print('  best of 2000 random paths',w,'real',act(1)[0])
    print('  sideways bulge that flips the arrow by half a turn: %.2e m; proton diameter 1.68e-15 m'%np.sqrt(4*TB*np.pi*hbar/(m*np.pi**2)))
    print('  arrow turns over flight S/h = %.2e'%(act(1)[0]/(2*np.pi*hbar)))
    # pond amplitude: fraction from neighbourhood
    x=np.linspace(-6,6,400001); u=np.exp(1j*phase(x)); dx=x[1]-x[0]; tot=(u*np.exp(-(x/3.5)**4)).sum()*dx; T2=(T(X0+1e-3)+T(X0-1e-3)-2*T(X0))/1e-6
    print('  sum over all |%.4f| angle %.1f deg; stationary phase predicts %.4f, 45 deg'%(abs(tot),np.degrees(np.angle(tot)),np.sqrt(LAM/T2)))
    # mirror end: full vs scraped
    x=np.linspace(.70,1.30,200001); u=np.exp(1j*mph(x)); keep=np.cos(mph(x)-mph(1.0))>0
    d=x[1]-x[0]; print('mirror end strip .70-1.30: full |%.4f| scraped |%.4f|; middle -.25..25 |%.4f|'%(abs(u.sum()*d),abs((u*keep).sum()*d),abs(np.exp(1j*mph(np.linspace(-.25,.25,200001))).sum()*.5/200001)))
