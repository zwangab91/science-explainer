# Numbers behind the entanglement report. Standard library only.
import math
from math import comb, sqrt, cos
from fractions import Fraction as F
# Delft 2015: chance that a 75% plan wins 196 or more of 245 rounds
p=sum(comb(245,k)*F(3,4)**k*F(1,4)**(245-k) for k in range(196,246)); print('Delft binom tail',float(p), 196/245)
# Zurich 2023: S=2.0747, 2^20 trials. Win rate, and the log10 of the binomial tail (largest term times a geometric series)
n=2**20; w=.5+2.0747/8; k=w*n
def lt(k):return math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)+k*math.log(.75)+(n-k)*math.log(.25)
k=round(k); r=((n-k)/(k+1))*3; print('Zurich win',w,'log10 tail ~',(lt(k)-math.log(1-r))/math.log(10))
# Quantum limit of the game, and match rates cos^2(angle/2) at 23 and 132 degrees
print('tsirelson',(2+sqrt(2))/4, 'cos2(x/2) 23,132',cos(math.radians(11.5))**2,cos(math.radians(66))**2)
# Light travel time over 1,280 m, in microseconds
c=299792.458; print('Delft light',1280/c*1e-3*1e6)
# Photon record S=2.82759 as a score
print('photon record score',.5+2.82759/8)
