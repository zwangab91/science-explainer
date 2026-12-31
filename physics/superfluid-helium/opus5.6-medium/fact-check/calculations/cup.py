# REWRITTEN from the inputs in the report: film rate 7.5e-5 cm3 per second per cm of rim, cup 1 cm wide and 2.7 cm deep, film 30 nm thick
import math
q=7.5e-5;r=.5;Q=q*2*math.pi*r;dh=Q/(math.pi*r*r)
print('level falls %.2f cm an hour; 2.7 cm takes %.2f h'%(dh*3600,2.7/dh/3600));print('film speed %.0f cm/s'%(q/30e-7));print('a 2.1 mm3 drop every %.1f s'%(2.1e-3/Q))
