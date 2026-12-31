# Fact-check calculations for the film "michelson-morley". Needs numpy. Run: python3 calc.py
import numpy as np
c=299792458.;yr=3.15576e7;h=6.62607015e-34;kB=1.380649e-23
print("== MM");v=29.78e3
print('L v2/c2 one orient',11*(3e4/c)**2,'2L v2/c2/ 550nm',2*11*(3e4/c)**2/550e-9,'NY-Boston 306km /29.78 =',306/29.78,'247.9 s ->',247.9*29.78,'hair/lag',1e-4/(11*1e-8),'.866:',np.sqrt(1-.87**2))
