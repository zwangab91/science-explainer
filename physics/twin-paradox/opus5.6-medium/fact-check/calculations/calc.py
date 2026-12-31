# Fact-check calculations for the film "twin-paradox". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== twin"); b=.8;g=1/np.sqrt(1-b*b);print('gamma',g,'Doppler recede',np.sqrt((1-b)/(1+b)),'approach',np.sqrt((1+b)/(1-b)),'Ben at turn, out-frame',5-b*4,'seam',2*b*4)
# flash counts by direct construction
ben=np.arange(1,11.);
def ada_rx(t): # tau at which Ada gets Ben's flash emitted at t
    # outbound x=.8T, light x=T-t
    T=t/(1-.8)
    if T<=5: return .6*T
    T=(8+t)/(1.8); return .6*T
print('Ada receives at own years',[round(ada_rx(t),2) for t in ben])
tau=np.arange(1,7.);em=[(ta/.6,.8*ta/.6 if ta<=3 else 8-.8*ta/.6) for ta in tau];print('Ben receives at',[round(T+x,2) for T,x in em])
print('CERN gamma 29.33 x 2.197 =',29.33*2.197)
print('6 yr path frac 2.2:',np.sqrt(1-.22**2))
