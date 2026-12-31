import numpy as np,datetime as d
print('10000 days from 4 Aug 1995:',d.date(1995,8,4)+d.timedelta(10000))
mu0=4e-7*np.pi;kB=1.380649e-23;e=1.602177e-19;h=6.62607e-34;hb=h/2/np.pi
R=.025;a=.002
for rho in(1.68e-8,1.72e-8):
    L=mu0*R*(np.log(8*R/a)-1.75);r=rho*2*np.pi*R/(np.pi*a*a);print('ring L %.2e r %.2e tau %.3f ms; left at 1 ms %.1f%%, 1.4 ms %.1f%%, 2 ms %.2f%%'%(L,r,L/r*1e3,*[100*np.exp(-t*1e-3*r/L) for t in(1,1.4,2)]))
print('internal diffusion time ms',mu0/1.68e-8*a*a/2.405**2*1e3)
for tau in(119450,144500):print('37 days left %.6f %%'%(100*np.exp(-37/365.25/tau)))
print('2D/kT Nb',3.05e-3*e/(kB*4.2),'kT meV',kB*4.2/e*1e3,'BCS 3.53kTc 9.25K meV',3.53*kB*9.25/e*1e3)
D=.17e-3*e;vF=2.03e6;xi=hb*vF/np.pi/D;print('Al BCS xi0 nm (free vF)',xi*1e9,'atoms: 1600nm/.286',1600/.286)
n=1.81e29;EF=11.7*e;x=1.6e-6
for nm,N in(('all electrons /2',n/2),('fraction Delta/EF',n/2*D/EF*1.5)):print('pairs in sphere of diameter xi,',nm,'%.1e'%(N*np.pi/6*x**3),' radius xi: %.1e'%(N*4*np.pi/3*x**3))
# Schrieffer-type estimate for xi 1e-4 cm
x=1e-6;print('xi=1 um, 1e-4 of electrons: %.1e'%(1e29/2*1e-4*np.pi/6*x**3))
print('trail: vF/omega_D: Al 428K',2.03e6/(kB*428/hb)*1e9,'nm')
Phi=2.067834e-15;print('MRI windings: 1.5T, .5 m2, 3000 turns: %.1e ; gravimeter .02T, 1.3e-3 m2 x1 turn %.1e'%(1.5*.5*3000/Phi,.02*1.3e-3/Phi))
# magnet over infinite plane, two charge discs (image), as check of floating height
Br=.65;M=Br/mu0;A=np.pi*.003**2;q=M*A;Lm=.022;m=6000*A*Lm;W=m*9.81;f=lambda z:mu0*q*q/4/np.pi*2*(1/(2*z)**2-2*z/((2*z)**2+Lm**2)**1.5)
z=np.linspace(.004,.03,4000);F=f(z);print('magnet g',m*1e3,'over a flat sheet floats at cm',100*z[np.argmin(abs(F-W))],'bowl depth cm',3.4*(1-np.cos(1.02)),'film height above bottom',3.4*(1-np.cos(1.02))+.2)
print('Hc lead mT at 4.2, 6.8:',80.3*(1-(4.2/7.19)**2),80.3*(1-(6.8/7.19)**2))
for K in(4.2,9.25,133,151):print(K,'K =',round(K-273.15,1))
iso=np.array([[198.0,4.177],[199.7,4.161],[200.6,4.156],[200.7,4.150],[202.0,4.143],[203.4,4.126]]);print('alpha',-np.polyfit(np.log(iso[:,0]),np.log(iso[:,1]),1)[0])
