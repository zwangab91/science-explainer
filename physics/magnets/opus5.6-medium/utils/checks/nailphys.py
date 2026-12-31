# Sanity check of the magnet-nail staging with SI units. Nail: 6 cm long, 2.7 mm radius shaft.
import numpy as np
mu0=4e-7*np.pi;g=9.81;rho=7870
A=(1.6e-2)**2;Br=0.4   # ferrite/Alnico-class horseshoe pole, 1.6 cm square
def B(z):  # on-axis field of a uniformly charged square pole face, sigma=Br
    a=np.sqrt(A)/2;return Br/np.pi*np.arctan(a*a/(z*np.sqrt(2*a*a+z*z)))
for z in(.01,.02,.04,.075):
    dB=(B(z-1e-4)-B(z+1e-4))/2e-4
    # long-ish nail lying crosswise: demag N~0.5 -> M=B/(mu0*N), capped at saturation
    M=min(B(z)/(mu0*.5),1.7e6);print(f'gap {z*100:.1f} cm  B={B(z)*1e3:.1f} mT  pull/weight={M*dB/(rho*g):.2f}')
print('time stretch of the filmed fall',np.sqrt((g*4.5/.06)/42))
