# Gap at the Sun's surface between two bodies released together at 1 au, whose pull differs by eta
import numpy as np
from scipy.integrate import quad
GM,AU,Rs=1.32712440018e20,1.495978707e11,6.957e8
x=Rs/AU;v=np.sqrt(2*GM*(1/Rs-1/AU));T=np.sqrt(AU**3/(2*GM))*(np.sqrt(x*(1-x))+np.arccos(np.sqrt(x)))
# independent: linearised gap d'' = 2GM d/r^3 + eta GM/r^2, integrated in regularised variable r=AU cos^2(q)
from scipy.integrate import solve_ivp
def f(q,y):
    r=AU*np.cos(q)**2;dt=np.sqrt(2*AU**3/GM)*np.cos(q)**2
    return [y[1]*dt,(2*GM*y[0]/r**3+GM/r**2)*dt]
s=solve_ivp(f,(0,np.arccos(np.sqrt(x))),[0,0],rtol=1e-10,atol=1e-3)
print(f'fall to the Sun: {T/86400:.1f} days, arrives at {v/1e3:.0f} km/s')
for e in(2.75e-15,5.5e-15,7e-15):print(f'  eta={e}: gap {e*T*v/2*1e3:.1f} mm (exact), {e*s.y[0,-1]*1e3:.1f} mm (step by step)')
