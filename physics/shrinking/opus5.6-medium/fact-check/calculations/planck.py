import numpy as np
hb=1.054571817e-34;c=2.99792458e8;G=6.6743e-11;e=1.602176634e-19
lp=np.sqrt(hb*G/c**3);Ep=np.sqrt(hb*c**5/G)
print('lP',lp,'rung',np.log10(.1/lp),'E_P J',Ep,'litres gasoline @34.2 MJ/L (HHV) / 32',Ep/34.2e6,Ep/32e6)
print('r_s of E_P mass',2*G*Ep/c**4)
print('hc/lP J',2*np.pi*Ep, 'litres',2*np.pi*Ep/32e6)
# quarks
mu,md=2.16,4.70; print('uud/mp',(2*mu+md)/938.272)
rp=0.8409; print('ZEUS 0.43e-3 fm / rp',0.43e-3/rp,'diam/width',0.86e-3/(2*rp),'1/',rp/0.43e-3)
A=12.0; mnuc=12*1822.888486-6; print('nucleus mass frac C',mnuc/(12*1822.888486))
print('atom/nucleus: vdW 1.7A /2.47fm*...',1.70e5/(2.47*np.sqrt(5/3)),1.70e5/2.47,0.77e5/(2.47*np.sqrt(5/3)))
for E in (6.8,13.6): print('hbar c/E, hc/E at',E,'TeV',hb*c/(E*1e12*e),2*np.pi*hb*c/(E*1e12*e))
for L in (22,37): print('contact scale',L,'TeV ->',hb*c/(L*1e12*e))
