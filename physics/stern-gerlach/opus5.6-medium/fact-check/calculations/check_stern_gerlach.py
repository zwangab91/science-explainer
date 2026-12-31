from math import *
# Einstein-de Haas: iron wire 0.3 mm diameter, full reversal of saturation magnetisation
Ms=1.71e6; e=1.602e-19; m=9.109e-31; rho=7870; 
for gp in(1.92,2.0):
  r=.15e-3
  # angular momentum change per volume = 2*Ms*(2m/(gp e)); moment of inertia per volume = rho r^2/2
  w=2*Ms*2*m/(gp*e)/(rho*r*r/2); print(gp,'deg/s',degrees(w))
# speed at the surface of a spinning ball of radius 2.82 fm, in units of c
hbar=1.0546e-34;c=2.998e8
r=2.82e-15
print('solid',2.5*(hbar/2)/(m*r)/c,'shell',1.5*(hbar/2)/(m*r)/c)
# beam deflection: 10 T/cm over 3.5 cm
mu=9.274e-24;MAg=107.87*1.6605e-27;k=1.380649e-23
for T in(1000,1273,1323):
  v=sqrt(4*k*T/MAg)  # typical v in beam
  print(T,'v',v,'split mm',2*.5*mu*1000/MAg*(.035/v)**2*1e3)
