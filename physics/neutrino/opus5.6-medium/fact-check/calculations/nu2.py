# electron CSDA range at 0.27 MeV in rock-like (SiO2) by Bethe integration
import numpy as np
me=.511;K=.307075
def S(T,ZA=.4993,I=139.2e-6):
    t=T/me;g=t+1;b2=1-1/g**2
    F=1-b2+(t*t/8-(2*t+1)*np.log(2))/(t+1)**2
    return .5*K*ZA/b2*(np.log(t*t*(t+2)/2/(I/me)**2)+F)
T=np.linspace(.01,.27,4000); print('range g/cm2',np.trapezoid(1/S(T),T),'mm at 2.7',np.trapezoid(1/S(T),T)/2.7*10)
