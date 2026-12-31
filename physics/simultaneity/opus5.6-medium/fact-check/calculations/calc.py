# Fact-check calculations for the film "simultaneity". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== sim");g=1.25;print('front meets Leo',12/1.6/c*1e9,'back',12/.4/c*1e9,'dt',g*.6*24/c*1e9,'Maya',12/c*1e9,g*12/c*1e9)
print('airliner',250*3.98e6/c**2*1e9,'equator',2*7.2921159e-5*np.pi*6378137**2/c**2*1e9,'andromeda d',1.4/c*2.5e6*365.25)
