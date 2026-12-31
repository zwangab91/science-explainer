# every number the narration states, from constants
import numpy as np
h=6.62607015e-34;hb=h/2/np.pi;c=299792458;G=6.67430e-11;e=1.602176634e-19;me=9.1093837e-31;u=1.66053907e-27;Rp=.84075e-15;Rq=.43e-18;MeV=e*1e6
lp=np.sqrt(hb*G/c**3);E=hb*c/lp
print('Planck length',lp,'rung',-1-np.log10(lp));print('energy to resolve it (hbar c / l)',E,'J =',E/34.2e6,'litres of gasoline (34.2 MJ/l)')
print('Schwarzschild radius of that energy / Planck length',2*G*E/c**4/lp)
print('quark radius limit / proton radius: 1 /',Rp/Rq,' rung',-1-np.log10(Rq))
print('LHC: hbar c / 13.6 TeV',hb*c/(13.6e6*MeV),'m;  29.5 TeV contact scale',hb*c/(29.5e6*MeV))
print('electron share of carbon-12 mass',6*me/(12*u),' nucleus share',1-6*me/(12*u))
print('three quark masses / proton (PDG 2.16,2.16,4.70 MeV)',(2*2.16+4.70)/938.272)
rn=np.sqrt(5/3)*2.4702e-15;print('carbon nucleus equivalent radius',rn,'; atom/nucleus (vdW .17 nm)',.17e-9/rn,'(covalent .076 nm)',.076e-9/rn)
print('DNA per cell',6.2e9*.34e-9,'m (6.2 billion base pairs, .34 nm each)')
print('light microscope limit, 500 nm, NA 1.0',.5*500/1.0,'nm')
