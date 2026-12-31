# First-principles numbers. Units MeV, fm, s, K.
import numpy as np
from mpmath import mp,mpf,quad,sqrt as S,exp,coulombf,coulombg
hc=197.3269804;e2=1.43996448;mpc=938.272088;kB=8.617333262e-11
T=1.55e7;kT=kB*T;mu=mpc/2
print('kT keV',kT*1e3,'mean KE rel 1.5kT',1.5*kT*1e3)
eta=lambda E,Z=1,m=mu:Z*e2/hc*np.sqrt(m/(2*E))
EG=2*mu*(np.pi*e2/hc)**2;E0=(np.sqrt(EG)*kT/2)**(2/3)
print('Gamow peak keV',E0*1e3,'width',4*np.sqrt(E0*kT/3)*1e3)
R=1.68 # 2*proton rms charge radius .84 ; also try 2.4
for E in(1.5*kT,E0):print('E keV',E*1e3,'turning point fm',e2/E,'ratio to 2fm',e2/E/2,'2pi eta',2*np.pi*eta(E),'exp',np.exp(-2*np.pi*eta(E)))
# full WKB to R and exact Coulomb penetrability s-wave
E=E0
for R in(1.68,2.4):
  b=e2/E;x=R/b;G=2*b*np.sqrt(2*mu*E)/hc*(np.arccos(np.sqrt(x))-np.sqrt(x*(1-x)))
  k=np.sqrt(2*mu*E)/hc;F=coulombf(0,eta(E),k*R);Gc=coulombg(0,eta(E),k*R)
  print('R',R,'V MeV',e2/R,'WKB',np.exp(-G),'exact P0=kR/(F2+G2)',k*R/(F**2+Gc**2),'1/(F2+G2)',1/(F**2+Gc**2),'T for sqrt',e2/R/kB,'mean',e2/R/1.5/kB)
# classical tail log10 P(E>V) relative MB
for V in(e2/2.4,e2/1.68):
  x=V/kT;print('log10 tail',(np.log(2/np.sqrt(np.pi)*np.sqrt(x))-x)/np.log(10))
print('protons in Sun',1.989e33*.71/1.6726e-24)
# alpha decay WKB: square well R, all Coulomb
amu=931.494
def alpha(Zd,Ad,E,r0,Rf=None):
  m=3727.379*Ad*amu/(3727.379+Ad*amu);R=Rf or r0*(Ad**(1/3)+4**(1/3));b=2*Zd*e2/E;x=R/b
  G=2*b*np.sqrt(2*m*E)/hc*(np.arccos(np.sqrt(x))-np.sqrt(x*(1-x)))
  v=np.sqrt(2*(E+0)/m)*2.998e23
  return R,b,2*Zd*e2/R,np.exp(-G),v/(2*R),np.log(2)*2*R/v*np.exp(G)
for n,a in{'U238':(90,234,4.27),'Po212':(82,208,8.954)}.items():
  for r0 in(1.2,1.25,1.3):print(n,r0,['%.3g'%z for z in alpha(*a,r0)],'yr %.3g'%(alpha(*a,r0)[-1]/3.156e7))
# electron barrier demo: E, V in eV, L nm
me=510998.95;h=197.3269804
for V,E in((3.2,0),(4.5,0)):print('decay const /nm',2*np.sqrt(2*me*(V-E))/h,'factor per 0.1nm',np.exp(.1*2*np.sqrt(2*me*(V-E))/h))
