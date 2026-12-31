# Fact-check calculations for the film "emc2". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== emc2")
for V_ in(.25,):Q=V_*.998*4186*75;print('Q',Q,'ng',Q/c**2*1e12,'rbc@97',Q/c**2*1e15/97,'@27',Q/c**2*1e15/27)
print('1g homes',9e13/3.6e6/np.array([10791,10500,10332]),'J',1e-3*c*c)
print('Sun',3.828e26/c**2,'frac 4.57Gyr',3.828e26/c**2*4.57e9*yr/1.9884e30,'wind 1.3e9 kg/s frac',1.3e9*4.57e9*yr/1.9884e30)
u=931.49410242;print('4H-He frac',(4*1.00782503190-4.00260325413)/(4*1.0078250319),'Si',(27.9769265344+1.0086649159-28.9764946643)*u)
print('TNT/petrol',46e6/c**2,46e6/4.5/c**2,'H2 burn',142e6/9/c**2)
print('quark',(2*2.16+4.70)/938.272,(2.16+2*4.7)/939.565)
