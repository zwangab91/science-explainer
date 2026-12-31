import numpy as np
hb=1.054571817e-34;c=2.99792458e8;e0=8.8541878128e-12
# gaussian-smeared vacuum E: <E_i^2>= hb c/(2 e0) * (1/3)*2 * int d3k/(2pi)^3 k exp(-k^2 s^2)
# = hbc/(3 e0) *4pi/(8pi^3) int k^3 e^{-k^2 s^2} dk = hbc/(3e0)/(2pi^2) * 1/(2 s^4)
for s in (0.82e-6,0.28e-6):
    E=np.sqrt(hb*c/(12*np.pi**2*e0*s**4)); print(s,E,'total 3 comp',E*3**.5)
