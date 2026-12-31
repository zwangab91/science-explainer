# Fact-check calculations for the film "muon-time-dilation". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== muon");tau=2.1969811e-6;H=1907
T=H/(.9952*c);print('T',T*1e6,'halvings',T/tau/np.log(2),'left',563*np.exp(-T/tau),'surv 15km',np.exp(-15e3/c/tau),'ctau',c*tau,'gamma',1/np.sqrt(1-.9952**2))
for R in(408/563,(408-11)/(563-13)):print('muon time',-tau*np.log(R)*1e6,'factor',T/(-tau*np.log(R)),'height',H*(-tau*np.log(R))/T)
for n,kmh in(('plane',900),('car',100),('walk',5)):
    be=kmh/3.6/c;print(n,'%.3g yr'%(1/(be*be/2)/yr))
