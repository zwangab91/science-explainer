import numpy as np
from scipy.integrate import quad
kT=8.617333262e-11*1.55e7;mu=938.272/2;S=4.09e-25 # MeV b
b=np.sqrt(2*mu)*np.pi/137.036
I=quad(lambda E:S*(1+11*E+121*E*E)*np.exp(-b/np.sqrt(E)-E/kT),0,.1,points=[.006],epsabs=0)[0]
sv=np.sqrt(8/(np.pi*mu))*kT**-1.5*I*2.998e10*1e-24
for rho,X in((150,.34),(150,.7),(100,.5)):n=rho*X/1.6726e-24;print('proton lifetime yr',rho,X,1/(n*sv)/3.156e7)
print('pp per s',2*3.828e26/(26.73*1.602e-13),'(upper; ppII halves some)')
k=np.sqrt(2*.058*3)/1.0546e-34;print('tennis zeros',2*k*.1/np.log(10))
