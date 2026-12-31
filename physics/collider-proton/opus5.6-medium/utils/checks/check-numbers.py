from math import *
c=299792458;mp=.93827209;C=26658.883;e=1.602176634e-19
for E in(450,6800):
  g=E/mp;print(E,'g',g,'lag m/s',c/(2*g*g),'beta %.10f'%(sqrt(1-1/g**2)))
g=6800/mp;T=C/c
print('lap us',T*1e6,'laps/s',1/T,'own ns',T/g*1e9,'own lap m',C/g,'diam',C/g/pi)
print('10h own s',36000/g)
gr=2*g*g-1;print('rel gamma %.4g'%gr,'1-b %.3g'%(1/(2*gr*gr)),'E PeV',gr*mp/1e6,'J',gr*mp*1e9*e,'1g drop h',gr*mp*1e9*e/(1e-3*9.81))
print('collision J',13.6e12*e)
D=2*g;print('ahead T for 5,20,1.9,293K',[t*D for t in(5,20,1.9,293)],'cone deg 1/g',degrees(1/g))
for T0 in(5,20):print(T0,'K falls to 1000K at deg',degrees(sqrt(D*T0/1000-1)/g))
print('proper acc g',g*g*c*c/2803.95/9.81)
R=0.8409;print('thickness lab fm',2*R/g,'rel',2*R/gr)
N=1.6e11
for pu,n in((60,1.6e11),(64,1.6e11)):print('pass per hit',n/pu, 'life h two expts',n/pu*T/2/3600,'own s',n/pu*T/2/g)
print('one Higgs per',80e-3/59.8e-12)
L=1000;print('see-vs-arrive lead for 1km gap, lab s',L/(2*c)/(2*g*g)*2,'own',L/(2*c)/(2*g*g)*2/g)
