# REWRITTEN for this folder: the first run was typed into the shell and not kept.
# W0: gravity and spin of the Earth at sea level
from math import sqrt
G=6.6743e-11;M=5.9722e24;c=299792458.;W0=62636856.0;a=26561.75e3;ly=9.4607e15;GMs=1.32712440018e20;Rs=6.957e8
grav=(W0-G*M/a)/c**2*86400e6;speed=G*M/a/2/c**2*86400e6
print('GPS clock, microseconds a day: height +%.1f, speed -%.1f, net +%.1f'%(grav,speed,grav-speed))
print('light at the edge of the Sun, arcseconds: %.3f'%(4*GMs/c**2/Rs*206264.8))
print('radius of the bend c^2/g, light-years: %.2f'%(c**2/9.81/ly))
