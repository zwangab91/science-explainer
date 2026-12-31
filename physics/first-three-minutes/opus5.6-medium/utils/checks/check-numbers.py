import numpy as np
hc=1.973269804e-13;eta=6.12e-10 # MeV cm->1.97e-11 fm.. use cm
hc=1.973269804e-11
from scipy.special import kn
# antinucleon/nucleon equilibrium ratio, chemical-potential solution
print('T MeV, t(ms), nbar/n')
for T,g in((150,25),(100,17.5),(60,15),(50,14.3),(45,14),(40,13.5),(35,12.8),(30,12)):
    neq=2*2*(938.9**2)*T/(2*np.pi**2)*kn(2,938.9/T)/hc**3  # nucleons (p+n)
    s=2*np.pi**2/45*g*(T/hc)**3;nb=8.7e-11*s
    r=nb/2/neq;x=r+np.sqrt(r*r+1);print(T,2.4/np.sqrt(g)/T**2*1e3,1/x**2, 'pairs per excess',neq/x/nb)
# quark excess in plasma
gs=61.4;s=2*np.pi**2/45*gs;nq=.75*1.2020569/np.pi**2*18;print('excess quarks per 1e9 antiquarks',3*8.7e-11*s/nq*1e9)
# ball holding today's observable universe
for Tn in(1.0022e10,):
    a=1.9454/Tn;print('radius at 1 s, ly',a*46.5e9*1.0)
z=np.load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'../src/phys/therm.npz'));Tnu=np.interp(1.,z['t'],z['Tn'])*1.160451812e10;print('Tnu(1s)',Tnu,'R ly',1.9454/Tnu*46.3e9)
# neutron survival if gate opened after 1 h
print('Xn at 1 h',.1275*np.exp(-(3600-200)/878.4))
# colour of a very hot black body
print('D in 250 g water',250/18.015*2*6.022e23*155.76e-6)
