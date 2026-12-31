# electron-(anti)neutrino appearance at T2K (295 km, 0.6 GeV), leading matter terms (Freund/Cervera expansion)
import numpy as np
s12,s13,s23=.307,.0220,.56;dm21=7.5e-5;dm31=2.51e-3;L,E=295,.6;rho=2.6
def P(d,anti):
    a=1.52e-4*rho*.5*E*(-1 if anti else 1);D=1.267*dm31*L/E;A=a/dm31;al=dm21/dm31;d=-d if anti else d
    t13=np.arcsin(s13**.5);t12=np.arcsin(s12**.5);t23=np.arcsin(s23**.5)
    x=s23*np.sin(2*t13)**2*np.sin((1-A)*D)**2/(1-A)**2
    y=al*np.sin(2*t13)*np.sin(2*t12)*np.sin(2*t23)*np.cos(t13)*np.sin(A*D)/A*np.sin((1-A)*D)/(1-A)
    z=al**2*(1-s23)*np.sin(2*t12)**2*np.sin(A*D)**2/A**2
    return x+y*np.cos(D+d)+z
for n,d in(('no CP violation (0)',0),('hinted value (-pi/2)',-np.pi/2)): print(n,'nu %.3f  antinu %.3f'%(P(d,0),P(d,1)))
