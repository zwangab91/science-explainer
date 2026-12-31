# REWRITTEN from the formula in the report: a bulge a*sin(pi t/T) adds pi^2 m a^2/(4T) to the action; the arrow is reversed when that is pi*hbar
import math
hb=1.054571817e-34;m=.150;T=1.2
print('reversed arrow at a = %.3g m'%math.sqrt(4*T*hb/(math.pi*m)))
L=6.;v=L/T;print('straight path score %.3f'%(.5*m*v*v*T))
for d in (16,19,24): print('CD, track 1.6 um, first order at',d,'deg: %.0f nm'%(1600*math.sin(math.radians(d))))
