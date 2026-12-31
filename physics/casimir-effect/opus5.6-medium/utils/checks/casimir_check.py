"""First-principles checks behind the film. T = 0 throughout unless stated. SI units.
1 mode sum minus integral with a smooth cutoff -> Casimir's formula, for any cutoff shape
2 real-frequency picture: resonances push harder, the frequencies between push less, net is inward
3 Lifshitz pressure for real gold  4 everyday comparisons"""
import numpy as np
from scipy.integrate import quad
from scipy.constants import hbar,c,pi,e,G,g as g0
P0=lambda a:pi**2*hbar*c/(240*a**4)
print("1) ENERGY PER AREA E(a) = (hbar c pi^2/4a^3) [ 1/2 F(0) + sum_{n>=1} F(n) - int F dn ],  F(n)=int_{n^2}^inf sqrt(u) f(k/kc) du")
def bracket(L,f):   # cutoff at mode number L, x=sqrt(u): F(n)=2 int_n^inf x^2 f(x/L) dx
    F=lambda n:2*quad(lambda x:x*x*f(x/L),n,n+45*L,epsabs=1e-13,epsrel=1e-13,limit=400)[0]
    N=int(45*L);s=.5*F(0)+sum(F(n) for n in range(1,N))
    I=2*quad(lambda x:x**3*f(x/L),0,45*L,epsabs=1e-13,epsrel=1e-13,limit=400)[0]
    return s-I
for name,f in (("exp(-x)",lambda x:np.exp(-x)),("exp(-x^2)",lambda x:np.exp(-x*x)),("exp(-x)(1+x)",lambda x:np.exp(-x)*(1+x))):
    print("  cutoff",name,[f"L={L}: {bracket(L,f)*-180:.5f}" for L in (2,4,8)],"-> 1 means bracket = -1/180 (Euler-Maclaurin, F'''(0) = -4)")
print("   E=-pi^2 hbar c/(720 a^3), P=-dE/da => pi^2 hbar c/(240 a^4)")
print("2) One polarization, waves straight across the gap (1D), mirror amplitude reflectivity r")
r=.9
g=lambda ka:(1-r**4)/abs(1-r*r*np.exp(2j*ka))**2
print(f"   inside/outside pressure: at a resonance {g(pi):.2f}, midway between {g(1.5*pi):.3f}; average over one period {quad(lambda x:g(x),pi,2*pi,points=[pi,2*pi],limit=400)[0]/pi:.4f}")
# net 1D force hbar/(pi c) int w (g-1) dw with cutoff vs imaginary axis
def net1(eps):
    from numpy import linspace,trapezoid
    x=linspace(0,60/eps,4_000_001);return trapezoid(x*(g(x)-1)*np.exp(-eps*x),x)
ex=-2*quad(lambda y:y*r*r*np.exp(-2*y)/(1-r*r*np.exp(-2*y)),0,60)[0]
print("   weighted net (g-1), cutoff ->0:",[round(net1(q),5) for q in(.1,.05,.02)],"exact (rotated axis):",round(ex,5),"negative = plates pushed together")
print("3) LIFSHITZ, gold: Drude 8.9 eV, 35.7 meV + six interband oscillators (Decca et al. 2007)")
wp=9.0*e/hbar;gam=.035*e/hbar
def P(a,eps):
    def inner(xi): # P = hbar/(2 pi^2) int dxi int k dk q sum r^2 e^{-2qa}/(1-r^2 e^{-2qa});  y=2qa
        ep=eps(xi);y0=2*xi*a/c
        def h(y):
            q=y/(2*a);k2=q*q-(xi/c)**2;K=np.sqrt(k2+ep*(xi/c)**2) if np.isfinite(ep) else np.inf
            rm,re=((1,-1) if not np.isfinite(ep) else ((ep*q-K)/(ep*q+K),(q-K)/(q+K)));x=np.exp(-y)
            return y*y*sum(s*s*x/(1-s*s*x) for s in(rm,re))
        return quad(h,y0,y0+60,epsrel=1e-7,limit=200)[0]/(2*a)**3
    s=c/(2*a);return hbar/(2*pi**2)*s*quad(lambda v:inner(v*s),1e-7,60,epsrel=1e-6,limit=200)[0]
A4=.080*g0
osc=[(3.05,.75,7.091),(4.15,1.85,41.46),(5.4,1.0,2.700),(8.5,7.0,154.7),(13.5,6.0,44.55),(21.5,9.0,309.6)]
def au(xi):
    x=xi*hbar/e;return 1+8.9**2/(x*(x+.0357))+sum(G/(w*w+x*x+g_*x) for w,g_,G in osc)
print('   oscillator check: sum g/w^2 =',round(sum(G/w**2 for w,_,G in osc),4),'(published 6.3175)')
drude=lambda xi:1+wp**2/(xi*(xi+gam))
print(f"   ideal limit check at 100 nm: {P(1e-7,lambda x:np.inf)/P0(1e-7):.6f}")
for a in(1e-8,2e-8,1e-7,5e-7,1e-6,3e-6):
    p=P(a,au);d=P(a,drude);print(f"   (free electrons only: ratio {d/P0(a):.3f}) a={a*1e9:6.0f} nm ideal {P0(a):.4g} Pa  gold {p:.4g} Pa  ratio {p/P0(a):.3f}  gold in A4 sheets {p/A4:.3g}, atm {p/101325:.3g}")
print("   exponent for gold between 100 and 50 nm: force ratio",round(P(5e-8,au)/P(1e-7,au),2))
print("4) sheet of 80 g/m2 paper",round(A4,4),"Pa; ideal 100 nm =",round(P0(1e-7)/A4,2),"sheets; 10 nm =",round(P0(1e-8)/101325,2),"atm; 100 um =",P0(1e-4),"Pa")
for th in(1e-6,1e-3):print(f"   gravity between two gold sheets {th*1e3} mm thick: {2*pi*G*(19300*th)**2:.2e} Pa")
print("   1 cm2 plates: gap where ideal Casimir = gravity (1 mm gold): %.1f um"%((pi**2*hbar*c/240/(2*pi*G*19.3**2))**.25*1e6))
