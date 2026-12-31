# Angular size of the dark patch for someone falling from rest far away into a non-spinning hole.
# Units: hole radius = 1. The faller moves inward at v = sqrt(1/x). For light of energy E at infinity
# leaving at angle A from straight outward, E = w(1 - v cos A) and b = x sin A / (1 - v cos A).
# The patch edge is where b equals the critical value 1.5 sqrt(3).
import numpy as np
bc=1.5*np.sqrt(3)
def solve(x):
    v=np.sqrt(1/x);A=np.linspace(0,np.pi,2000001);n=np.cos(A)
    with np.errstate(invalid='ignore'): return A,x*np.sin(A)/(1-v*n)
for x in (3.,1.0,.5,.1,.01):
    A,b=solve(x);i=np.where(b>bc)[0]
    if len(i): print(x,'dark patch angular diameter',np.degrees(A[i[-1]] if x<=1.5 else A[i[0]])*2)
