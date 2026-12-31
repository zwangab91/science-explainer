import numpy as np
_x,_w=np.polynomial.legendre.leggauss(4000)
def quad(f,a,b,limit=0):
    t=(b-a)/2*_x+(a+b)/2
    return ((b-a)/2*sum(w*f(q) for q,w in zip(t,_w)),0)
# visible sky from surface R (rs=1 units => u=rs/R) static observer: ray leaving at tangent (psi=90) deflection -> asymptotic angle from vertical
G=6.674e-11;c=2.998e8;Ms=1.989e30
rs=2*G*1.4*Ms/c**2
def phi_inf(x,alpha):  # x=R/rs ; alpha local emission angle from vertical; angle swept to infinity (R>1.5rs or outward rays)
    b=x*np.sin(alpha)/np.sqrt(1-1/x)
    # phi=int_R^inf dr/(r^2 sqrt(1/b^2-(1-1/r)/r^2)); u=1/r, u=u0(1-s^2)
    u0=1/x
    f=lambda s: 2*u0*s/np.sqrt(max(1/b**2-(1-u0*(1-s*s))*(u0*(1-s*s))**2,1e-300))
    return quad(f,0,1,limit=400)[0]
for R in (12e3,13e3,11.4e3,11.7e3):
    a=np.degrees(phi_inf(R/rs,np.pi/2-1e-7)); print('R',R,'horizon ray comes from',round(a,1),'deg ; sky fraction',round((1-np.cos(np.radians(a)))/2,4), 'time factor',1/np.sqrt(1-rs/R))
print('rs km',rs/1e3,'photon sphere diameter km (3rs)',3*rs/1e3,'R',1.5*rs/1e3)
# below photon sphere escape cone half angle static
def cone(x): return np.degrees(np.arcsin(1.5*np.sqrt(3)/x*np.sqrt(1-1/x)))
for x in (9/8,1.01,9.4/2/ (rs/2e3)/1 if 0 else 9.4e3/ (2*rs) ): print('x',x,'cone',cone(x) if x<1.5 else 180-cone(x))
x=9/8;h=cone(x);print('Buchdahl half angle',h,'fraction local sky',(1-np.cos(np.radians(h)))/2)
# collapse freefall from rest at 9/8 rs: E=sqrt(1-8/9)=1/3 ; at horizon crossing: angle of critical ray b=sqrt27/2 rs seen
def ff(x0,x):
    E=np.sqrt(1-1/x0); b=1.5*np.sqrt(3)
    # static-frame-free: use local orthonormal freefall frame: photon energy k: outside: incoming photon from up. at horizon use k.u = finite
    f=1-1/x; pr=-np.sqrt(1-f*b*b/x**2)  # dr/dl for photon inward with energy 1
    vr=-np.sqrt(E*E-f)
    w=(E*1 - vr*pr)/f if abs(f)>1e-6 else None
    # sin(theta)=(b/r)/w
    s=(b/x)/w; return w,s
for x in (1.0001,1.001,1.01):
    w,s=ff(9/8,x); print(x,'w',w,'theta from overhead',np.degrees(np.arcsin(s)))
# time of collapse from 9/8rs to rs in proper time (dust)
x0=9/8; tau=quad(lambda x:1/np.sqrt(max(1/x-1/x0,1e-300)),1,x0)[0]*rs/c; print('proper fall time ms',tau*1e3)
M=1.4*Ms;R=12e3; z=np.sqrt(1-rs/R); g=G*M/R**2/z; print('g/ge',g/9.81)
h=1.;t=np.sqrt(2*h/g);v=np.sqrt(2*g*h);print('fall 1 m t us',t*1e6,'v m/s',v,'KE 2.5g',.0025*g*h,'J tons TNT',.0025*g*h/4.184e9)
