# Numbers behind the quantum teleportation report. Standard library only.
import math
from math import sqrt,sin,cos,pi
# Earth-Mars distance averaged over all pairs of positions on the two real (elliptical) orbits, as light time in minutes
a1,e1,a2,e2=1.0,.0167,1.5237,.0934
m=400
def orb(a,e,L,w):
    E=L
    for _ in range(30):E=L+e*sin(E)
    x=a*(cos(E)-e);y=a*sqrt(1-e*e)*sin(E); return x*cos(w)-y*sin(w),x*sin(w)+y*cos(w)
A=[orb(a1,e1,2*pi*i/m,math.radians(102.9)) for i in range(m)];B=[orb(a2,e2,2*pi*i/m,math.radians(336)) for i in range(m)]
d=sum(math.hypot(x-u,y-v) for x,y in A for u,v in B)/m/m; print('Mars mean AU',d,'min',d*499.005/60, '225 million km, min',225e6/299792.458/60)
# Atoms in a 70 kg body from rounded textbook masses of O, C, H, N in grams
mol=43000/16+16000/12+7000/1+1800/14; print('moles',mol,'atoms',mol*6.022e23)
# 2 bits per atom at 10^12 bits per second, in years
print('atoms data yrs',7e27*2/1e12/3.156e7)
