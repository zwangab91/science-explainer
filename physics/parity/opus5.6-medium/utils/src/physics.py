"""First-principles numbers behind the film. Pure Gamow-Teller 60Co(5+) -> 60Ni(4+), V-A theory:
W(theta) = 1 + A P (v/c) cos(theta), theta measured from the nuclear polarisation axis.
A for GT J->J-1 is -lambda = -1 (Jackson, Treiman, Wyld 1957)."""
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad
me=510.99895;Q=317.9;Z=28;al=1/137.036;R=1.2*60**(1/3)/386.159
def spec(T):
    E=T/me+1;p=np.sqrt(E*E-1);g=np.sqrt(1-(al*Z)**2);y=al*Z*E/p
    F=2*(1+g)*(2*p*R)**(2*g-2)*np.exp(np.pi*y)*np.exp(2*np.real(loggamma(g+1j*y))-2*loggamma(2*g+1).real)
    return F*p*E*(Q/me+1-E)**2
b=lambda T:np.sqrt(1-1/(T/me+1)**2)
I=lambda f:quad(f,1e-3,Q-1e-6,limit=300)[0]
n=I(spec);Tm=I(lambda T:T*spec(T))/n;bm=I(lambda T:b(T)*spec(T))/n
print(f"mean kinetic energy {Tm:.1f} keV (evaluated value 95.8); mean v/c {bm:.3f}")
A=-1.
for P in(1,.6):
    a=A*P*bm;print(f"P={P}: W=1{a:+.3f}cos; hemisphere opposite spin {50*(1-a/2):.1f}%, along {50*(1+a/2):.1f}%; pole ratio {(1-a)/(1+a):.2f}")
muN=5.0507837e-27;k=1.380649e-23;mu=3.799;J=5
def B(BT,T):
    m=np.arange(-J,J+1);w=np.exp((m-J)*mu*muN*BT/(J*k*T));return (m*w).sum()/w.sum()/J
from scipy.optimize import brentq
for T in(.003,.01):print(f"T={T} K: field at nucleus for P=0.6: {brentq(lambda x:B(x,T)-.6,.01,2000):.1f} T")
for T in(.003,.01,.03,.1,1,4,293):print(T,"K  P at fixed 0.01K-calibrated field: %.4f"%B(brentq(lambda x:B(x,.01)-.6,.01,2000),T))

import json
Ts=np.linspace(1e-3,Q-1e-3,4000);c=np.cumsum(spec(Ts));c/=c[-1];u=(np.arange(256)+.5)/256
json.dump([round(float(x),4) for x in b(np.interp(u,c,Ts))],open("beta.json","w"))
