from math import *
G=6.6743e-11;c=299792458.;Ms=1.98847e30;pc=3.0857e16;ly=9.4607e15
# distances
for D in (230,410,570,440):print(D,"Mpc =",D*1e6*pc/ly/1e9,"Gly (luminosity)")
# lookback at z, Planck15
import numpy as np
def look(z,H0=67.8,Om=0.308):
    zz=np.linspace(0,z,20001);f=1/((1+zz)*np.sqrt(Om*(1+zz)**3+1-Om));return np.trapezoid(f,zz)*977.8/H0
for z in (0.05,0.09,0.12):print("z",z,"lookback Gyr",look(z))
d=4.2465*ly
print("Proxima trillion km",d/1e15,"h=1e-21 ->",1e-21*d*1e6,"um; dL/L (h/2)->",0.5e-21*d*1e6,"um")
E=3*Ms*c*c;print("E 3Msun J",E,"peak P 3.6e49 W; Lsun",3.6e49/3.828e26)
# starlight: luminosity density ~2e8 Lsun/Mpc^3? observable volume
R=14.3e3;V=4/3*pi*R**3 # Mpc^3 comoving
for j in (1e8,2e8):print("j",j,"L_univ W",j*3.828e26*V, "ratio",3.6e49/(j*3.828e26*V))
print("LIGO separation light time ms 3002 km", 3.002e6/c*1e3)
# inspiral: chirp mass 30 (detector frame)
def f_t(tau,Mc): return 1/(8*pi)*(5/tau)**(3/8)/(1)*(G*Mc*Ms/c**3)**(-5/8)/1*1
Mc=30.4
for tau in (0.2,0.15,0.1,0.05):print("tau",tau,"f",(5/(256*tau))**(3/8)*(G*Mc*Ms/c**3)**(-5/8)/pi)
# distance spanned 4km h=1e-21
print("4 km *1e-21 =",4e-18,"m; proton radius .84e-15")
