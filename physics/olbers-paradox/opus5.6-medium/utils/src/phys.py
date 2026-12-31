import numpy as np
c=2.998e8;Msun=1.989e30;Rs=6.957e8;Ls=3.828e26;Mpc=3.0857e22;ly=9.461e15;sb=5.670e-8
# present stars: stellar mass density (living+remnants) ~ 2.5-3.5e8 Msun/Mpc3 (Chabrier); living ~0.75
rho=3.0e8*0.75*Msun/Mpc**3
# Chabrier 2003 system-ish IMF, old population: turnoff ~1 Msun, plus giants added by luminosity
m=np.geomspace(.08,1.0,4000)
xi=np.where(m<1,0.158*np.exp(-np.log10(m/0.079)**2/(2*.69**2)),0.0)/m
R=m**0.9;L=np.where(m<.43,.23*m**2.3,m**4)
I=lambda f:np.trapezoid(f,m)
n=rho/(I(xi*m)/I(xi)*Msun); R2=I(xi*R*R)/I(xi)
sig=np.pi*Rs**2*R2
print("mean mass",I(xi*m)/I(xi),"n /m3",n,"n per Mpc3 %.2e"%(n*Mpc**3),"<R2>",R2)
print("lambda dwarfs only %.2e ly"%(1/(n*sig)/ly))
# simple 'all suns' alternative
for rr in (1,.3):
  nn=3e8*rr*Msun/Msun/Mpc**3; print("suns-only density factor",rr,"%.2e ly"%(1/(nn*np.pi*Rs**2)/ly))
# luminosity density approach: 1.7e8..2.5e8 Lsun/Mpc3 bolometric now; Sun-like surfaces
for j in (2e8,4e8): print("j=%.0e -> lambda (solar surface) %.2e ly"%(j,1/(j*np.pi*Rs**2/Mpc**3)/ly))
Bs=sb*5772**4/np.pi; print("sun surface radiance",Bs,"W/m2/sr; EBL 50e-9 ->",50e-9/Bs, " optical 11e-9*->",25e-9/Bs)
Om=np.pi*(Rs/1.496e11)**2;print("sun solid angle",Om,"whole sky/sun",4*np.pi/Om,"half",2*np.pi/Om)
print("forest: step .75 m /(13.8e9/lam):", [(l,.75*l/13.8e9/1.496e11) for l in (1e23,1e24,3e24)],"AU")
