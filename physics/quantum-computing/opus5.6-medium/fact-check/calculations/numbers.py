# Numbers behind the quantum computing report. Standard library only.
import cmath
from math import sqrt,asin,sin,pi
# Search of 64 boxes: chance (%) of finding the prize after each round
N=64;t=asin(1/sqrt(N)); print('grover',[(k,round(100*sin((2*k+1)*t)**2,3)) for k in range(0,14)])
print('million boxes, rounds',pi/4*1000, 'k*',round(pi/(4*asin(1e-3))-.5))
print('wave heights after round 1: right, wrong',3-4/N,1-4/N, 'average tries one by one',(N+1)/2)
# Factoring 21: remainders of powers of 2, and the spikes from 128 steps
print('21 rem',[pow(2,i,21) for i in range(8)])
M=128
pk=[sum(abs(sum(cmath.exp(2j*pi*x*y/M) for x in range(s,M,6)))**2 for s in range(6))/M**2 for y in range(M)]
print('peaks',[(y,round(q,3)) for y,q in enumerate(pk) if q>.05], 'sum',sum(pk))
