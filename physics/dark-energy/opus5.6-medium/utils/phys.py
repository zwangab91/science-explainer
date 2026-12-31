"""All cosmology in the film. Units: Gyr, H0 in 1/Gyr."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.interpolate import interp1d
KM=1/977.792 # km/s/Mpc -> 1/Gyr
Or=9.1e-5
W0,WA=-.82,-.63  # DES Y6 + DESI DR2 + CMB, arXiv:2605.27221 (3.0 sigma); s0=.05, sa~.195, FoM=222
OM,H0=.311,67.4*KM
def X(a,w0=W0,wa=WA): return a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))
def age(a,Om,h0,f): return quad(lambda x:1/(x*h0*np.sqrt(Om/x**3+Or/x**4+(1-Om-Or)*f(x))),1e-8,a,limit=300)[0]
one=lambda a:1.
if __name__=='__main__':
    for n,Om,f in(('LCDM',.311,one),('w0wa',OM,X)):
        t0=age(1,Om,H0,f);print(n,'age',t0)
        g=lambda a:-.5*Om/a**3+(1-Om)*f(a)*(-.5)*(1+3*(-1 if f is one else W0+WA*(1-a)))
        from scipy.optimize import brentq
        ac=brentq(g,.3,.95);print(' accel starts z',1/ac-1,'lookback',t0-age(ac,Om,H0,f),'age',age(ac,Om,H0,f))
        print(' q0',-g(1.))
    ap=1-(1+W0)/(-WA);t0=age(1,OM,H0,X);print('peak a',ap,'z',1/ap-1,'X',X(ap),'drop',1-1/X(ap),'lookback',t0-age(ap,OM,H0,X))
    # band
    rho=-np.sqrt(1-(1/222/(.05*.195))**2);print('rho',rho);r=np.random.default_rng(1)
    s=r.multivariate_normal([W0,WA],[[.05**2,rho*.05*.195],[rho*.05*.195,.195**2]],20000)
    for a in(.5,.6,.7,.714,.8,.9):print(a,1/a-1,'back',t0-age(a,OM,H0,X),np.percentile(X(a,s[:,0],s[:,1]),[16,50,84]))
    pk=1+(1+s[:,0])/s[:,1];k=(pk>.3)&(pk<1);tb=np.array([t0-age(q,OM,H0,X) for q in np.percentile(pk[k],[16,50,84])]);print('peak lookback range',tb)
    # dark energy in an Earth volume
    G=6.6743e-11;h=67.4e3/3.0857e22;rc=3*h*h/(8*np.pi*G);rl=rc*.689;V=4/3*np.pi*6.371e6**3;print('rho_L',rl,'mg in Earth',rl*V*1e6,'1mm grains',rl*V/(2650*np.pi/6*1e-9))
    from math import erfc
    for sg in(3,3.2,4.2,5):print(sg,1/erfc(sg/2**.5))
    # SN: distance vs decelerating universe at z=.5
    E=lambda Om,Ol:(lambda z:1/np.sqrt(Om*(1+z)**3+Ol+(1-Om-Ol)*(1+z)**2))
    from math import sinh,sqrt
    def dL(Om,Ol,z=.5):
        q=quad(E(Om,Ol),0,z)[0];k=1-Om-Ol;return (sinh(sqrt(k)*q)/sqrt(k) if k>1e-6 else q)
    print('dL ratio vs Om=.3 open',dL(.3,.7)/dL(.3,0),'flux',(dL(.3,0)/dL(.3,.7))**2,' vs Om=.2 open',dL(.3,.7)/dL(.2,0),'vs EdS',dL(.3,.7)/dL(1,0),(dL(1,0)/dL(.3,.7))**2)
