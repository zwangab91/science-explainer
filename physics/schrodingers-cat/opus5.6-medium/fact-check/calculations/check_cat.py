# WRITTEN AFTERWARDS. During the check these were worked out by hand; no script existed.
from math import *
print('no decay yet, %',[round(100*2**(-t/60),1) for t in(10,25,40,55,60)])
# air molecules hitting a cat: n*v/4 per square meter, at 1 atm and 293 K; cat's skin taken as 0.25 square meters
k=1.380649e-23; T=293; m=28.97*1.6605e-27; n=101325/(k*T); v=sqrt(8*k*T/(pi*m))
print('hits per billionth of a second',n*v/4*.25*1e-9)
print('clump: separation over own width',133/8.2)
