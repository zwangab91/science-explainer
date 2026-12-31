# gaps between mass peak, brightest galaxy and gas in the real Bullet Cluster, from positions in Clowe et al. 2006 (4.413 kpc per arcsecond)
import numpy as np
c=np.cos(np.radians(55.94))
for name,plasma,peak in (('main cluster',((30.2-35.3)*15*c,20.4),(2.5,-11.5)),('smaller cluster',((21.2-16)*15*c,5.1),(7.1,6.5))):
    a,b=np.array(plasma),np.array(peak);k=np.hypot(*(a-b))*4.413
    print(name,'brightest galaxy to gas %.0f kpc, mass peak to gas %.0f kpc = %.0f thousand light-years'%(np.hypot(*a)*4.413,k,k*3.2616))
