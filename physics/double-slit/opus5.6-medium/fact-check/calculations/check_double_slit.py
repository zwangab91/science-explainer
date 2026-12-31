import numpy as np
q=1.602176634e-19;m=9.1093837e-31;h=6.62607015e-34;c=299792458
E=600*q; p=np.sqrt(2*m*E*(1+E/(2*m*c*c))); g=1+E/(m*c*c); v=p/(g*m)
print('v',v,'lambda pm',h/p*1e12); print('spacing at 1 Hz km',v/1e3,' rate for 2300 km',v/2.3e6,'Hz','; 6235 in 2h ->',6235/7200,'Hz ->',v/(6235/7200)/1e3,'km')
print('fringe angle mrad',h/p/272e-9*1e3)
# mean spacing 1 Hz total rate; fraction of time >1 electron in 1 m machine
print('P(another within 1 m) at 1Hz',1/v,' at 2300 km',1/2.3e6)
# atoms in cluster
u=1.66053907e-27; print('Na atoms at 170 kDa',170e3/22.99, 'diam nm', 2*(3*170e3*u/(970*4*np.pi))**(1/3)*1e9)
