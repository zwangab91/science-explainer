import numpy as np
h=6.62607015e-34;e=1.602176634e-19;c=299792458
for f in(1e18,1e19,2.8e15,448e12,5e14,1e8):print(f,'Hz',c/f,'m',h*f/e/1e3,'keV')
print('sqrt of strengths',(8.9875517862e9/1e-7)**.5,' Weber constant / root 2',439450/2**.5)
print('nearest star',4.2465*9.4607e12/1e12,'trillion km')
print('Fizeau 70,948 leagues',70948*40000/360/25,'km/s; 70,843 leagues',70843*40000/360/25,'km/s')
# X-rays in skin: energy (keV), attenuation (cm2/g) read between the NIST soft-tissue table points
rho=1.09
for E,mu in((4.14,75.5),(16.5,1.42),(41.4,.262)):
    print(E,'keV mean depth mm',10/(mu*rho),'through 2 mm skin',np.exp(-mu*rho*.2))
# as quoted in the report: density 1.06, 1.5 mm of skin, 74 cm2/g at 4.14 keV
for E,mu in((4.14,74.),(41.4,.262)):
    print(E,'keV mean depth mm',10/(mu*1.06),'through 1.5 mm skin',np.exp(-mu*1.06*.15))
