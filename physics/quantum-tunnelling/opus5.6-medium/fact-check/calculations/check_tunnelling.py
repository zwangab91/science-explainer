import numpy as np
from math import *
def quad(f,a,b,**k):
  E=np.linspace(a,b,400001);y=f(E);return [float(((y[1:]+y[:-1])/2).sum()*(E[1]-E[0]))]
hc=197.3269804;e2=1.43996448;mp=938.272088;kB=8.617333262e-11;mu=mp/2
for T in(1.5e7,1.57e7):
  kT=kB*T; EG=2*mu*(pi*e2/hc)**2;E0=(sqrt(EG)*kT/2)**(2/3)
  print('T',T,'kT keV',kT*1e3,'Gamow',E0*1e3,'turn fm',e2/E0,'diam',e2/E0/1.682,'avg pair turn diam',e2/(1.5*kT)/1.682,'exp(-2pieta)',exp(-sqrt(EG/E0)))
print('needed T for 1.5kT=barrier r=1.68,2.4,3:',[e2/r/1.5/kB/1e9 for r in(1.68,2.4,3)])
kT=kB*1.57e7
for V in(e2/1.68,e2/2.4,e2/3.0):
  x=V/kT;print('log10 tail',(log(2/sqrt(pi)*sqrt(x))-x)/log(10))
# classical collision number in Sun lifetime: N * n * sigma(100 barn=1e-22cm2 ..1e-16) * v * t
print('log10 generous collisions',log10(1e57*1e26*1e-16*1e8*1.45e17))
# pp lifetime at centre, Bahcall-type model rho 150, X .34 ; T 15.7
def life(T,rho,X):
  kT=kB*T;b=np.sqrt(2*mu)*pi/137.036
  I=quad(lambda E:4.05e-25*(1+11.2*E)*np.exp(-b/np.sqrt(E)-E/kT),1e-6,.15,points=[.006],epsabs=0)[0]
  sv=sqrt(8/(pi*mu))*kT**-1.5*I*2.998e10*1e-24
  n=rho*X/1.6726e-24;return 1/(n*sv)/3.156e7
print('lifetime Gyr centre',life(1.57e7,150,.34)/1e9,'mid-core 13MK rho 90 X .55',life(1.3e7,90,.55)/1e9)
print('pp/s from luminosity upper',2*3.828e26/(26.73*1.602e-13),'from pp nu flux 5.98e10 ->',5.98e10*4*pi*(1.496e13)**2)
# alpha
for V0 in(0,40,100):
  v=sqrt(2*(4.27+V0)/3727.4)*2.998e23;R=1.25*(234**(1/3)+4**(1/3));print('alpha hits/s V0',V0,v/(2*R))
k=sqrt(2*.058*3)/1.0546e-34;print('tennis zeros',2*k*.1/log(10),'atoms in body',7e27)
print('SiO2 atom spacing nm',(1e21/(2.2/60.08*6.022e23*3))**(1/3),'7,10nm->',[L/((1e21/(2.2/60.08*6.022e23*3))**(1/3)) for L in(5,7,10)])
# film wall T for L, independent
V0=3.;k0=2.;s=5.
kk=np.linspace(1.4,2.44,4001);w=np.exp(-2*s*s*(kk-k0)**2);w/=w.sum()
def T(k,L):
  E=k*k/2;q=np.sqrt(2*(V0-E)+0j);M=.25*(np.exp(q*L));return (1/(1+V0**2*np.sinh(q*L)**2/(4*E*(V0-E)))).real
print('T(L)',[round((w*T(kk,L)).sum(),5) for L in(1.26,2.13,3.02)])
