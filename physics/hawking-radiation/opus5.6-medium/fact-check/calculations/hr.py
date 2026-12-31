import numpy as np
hb=1.0546e-34;G=6.674e-11;c=2.998e8;k=1.381e-23;yr=3.156e7;Ms=1.989e30
T=lambda M:hb*c**3/(8*np.pi*G*M*k)
D=lambda M:4*G*M/c**2
# Page 1976: alpha = dM/dt M^2 coefficient in units hbar c^4/G^2 : photons+gravitons 3.4+0.4 ... 
ap=3.371e-5; ag=3.84e-6; anu=3*3.27e-5/2*1.0 # per nu flavor (nu+nubar) Page: 8.1830e-5 per ? handled below
C=hb*c**4/G**2
def life(M,a): return M**3/(3*a*C)/yr
simple=1/(15360*np.pi)
for M in (Ms,.12*Ms,1.3e20,7.3e14):
    print(f'M {M:.3g} T {T(M):.3g} D {D(M):.3g} life(photon+grav) {life(M,ap+ag):.3g}  blackbody formula {life(M,simple):.3g}  +3nu(8.18e-5 *3/2.. ) {life(M,ap+ag+3*8.183e-5/2):.3g} {life(M,ap+ag+3*4.09e-5):.3g}')
# power at 1000 deg
Tk=1273;M=hb*c**3/(8*np.pi*G*Tk*k);print('M at 1000C',M,'P',(ap)*C*c**2/M**2,'W', 'D nm',D(M)*1e9)

# --- rewritten 31 Dec 2026: the last version of this sum was typed into the shell and not kept.
# Page's 8.183e-5 is for one neutrino type plus its antiparticle, so three types give 3*8.183e-5.
# The loop above halves it and is not what the report uses.
for M in (1.2e20,7.3e14): print(f'report values: M {M:.3g} kg, time left {life(M,ap+ag+3*8.183e-5):.2g} years')
