from math import *
h=6.62607015e-34;c=2.99792458e8;e=1.602176634e-19
nm=h*c/e*1e9
print('PE',nm/2.36,nm/700,nm/450,nm/450-2.36, 'speeds',[sqrt(2*(nm/l-2.36)*e/9.109e-31) for l in(450,400)])
print('hits per electron/s 1 kW/m2 all absorbed 30nm',1000/(nm/700*e)/(2.54e28*30e-9),'UVB 300nm',nm/300,'heater peak 1200K um',2898/1200)
print('Millikan lines eV',[round(nm/l,3) for l in(546.1,433.9,404.7,365.0,312.6,253.5)])
# ADDED AFTERWARDS: this one was worked out by hand during the check.
# Hot-electron lifetime, tau = 263 rs^-2.5 / (E-EF)^2 femtoseconds (cond-mat/9910326), sodium rs 3.93, red photon 1.77 eV
print('hot electron lifetime fs',263*3.93**-2.5/1.77**2)
