import numpy as np
from math import *
GM=1.32712440018e20; au=1.495978707e11; Rs=6.957e8; c=299792458.
# analytic radial fall time from rest at r0 to r
def T(r,r0,GM):
    x=r/r0
    return sqrt(r0**3/(2*GM))*(sqrt(x*(1-x))+acos(sqrt(x)))
def v(r,r0,GM): return sqrt(2*GM*(1/r-1/r0))
t0=T(Rs,au,GM); print("fall time days",t0/86400,"speed km/s",v(Rs,au,GM)/1e3)
# separation: dt = -eta/2 * T at fixed r ; dr = v*dt
for lab,eta in [("2sig total 2*2.7e-15+|1.5|? ",7e-15),("2sig",2*sqrt(2.3**2+1.5**2)*1e-15),("1sig",sqrt(2.3**2+1.5**2)*1e-15),("central",1.5e-15)]:
    dt=eta*t0/2; print(f"{lab:30s} eta={eta:.2e} dt={dt:.3e}s gap at Sun surface={v(Rs,au,GM)*dt*1e3:.2f} mm ; naive eta*d={eta*au*1e3:.2f} mm")
# numeric check with RK4 in relative coordinate (linearised)
import numpy as np
def rhs(y): 
    r,vv,d,dd=y
    a=-GM/r**2
    return np.array([vv,a,dd, 2*GM/r**3*d - 7e-15*GM/r**2])
y=np.array([au,0.,0.,0.]);t=0
while y[0]>Rs:
    h=1e-4*sqrt(y[0]**3/GM)
    k1=rhs(y);k2=rhs(y+h/2*k1);k3=rhs(y+h/2*k2);k4=rhs(y+h*k3); y0=y.copy();y=y+h/6*(k1+2*k2+2*k3+k4);t+=h
print("numeric: t days",t/86400,"gap mm (eta=7e-15)",abs(y[2])*1e3,"v",y[1]/1e3)
# where gap = 1 mm would hold
for f in (0.5,0.2,0.1,0.05): 
    r=f*au; print(f, "au: gap mm eta 7e-15", v(r,au,GM)*7e-15*T(r,au,GM)/2*1e3)
