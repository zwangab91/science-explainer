# numbers quoted in the film, from first principles
import numpy as np
k=1.380649e-23;NA=6.02214076e23;m=18.015e-3/NA
def D(a,T=293.15,eta=1.002e-3): return k*T/(6*np.pi*eta*a)
T=293.15;a=.5e-6;eta=1.002e-3;n=998.2/m
v=np.sqrt(8*k*T/np.pi/m);J=n*v/4;hits=J*4*np.pi*a*a
pn=2*m*np.sqrt(np.pi*k*T/2/m)  # flux-weighted mean normal momentum transfer
print('hits/s (kinetic estimate)',hits,'mean speed',v)
print('one hit shift',pn/(6*np.pi*eta*a)/1e-15,'fm ; proton width',2*.8409)
print('D um2/s',D(a)*1e12,'1D rms 1s',np.sqrt(2*D(a))*1e6,'1D 60s',np.sqrt(120*D(a))*1e6)
for t in(60,240):print(t,'s 2D rms um',np.sqrt(4*D(a)*t)*1e6)
print('pollen 100um grain: 1D rms per s um',np.sqrt(2*D(50e-6))*1e6,' velocity relax time s',1050*2/9*a*a/eta)
print('Einstein 1905 (17C, eta .0135, N 6e23): ',np.sqrt(2*8.31e7*290/6e23/(6*np.pi*.0135*.5e-4))*1e4,'um')
print('Perrin 30 s 1D rms',np.sqrt(60*D(.53e-6))*1e6)
print('share 3/2kT',1.5*k*T,'total per 18 g',1.5*k*T*NA,'J')
# a person: sqrt(2Dt) fails, because the drift is only forgotten after m/(6 pi eta R), hours; in 1 s the body coasts at sqrt(kT/m)
print('person 70 kg: memory s',70/(6*np.pi*1.002e-3*.3),' 1D drift in 1 s',np.sqrt(1.380649e-23*293.15/70)*1e3,'mm; 3D',np.sqrt(3*1.380649e-23*293.15/70)*1e3,'mm')
