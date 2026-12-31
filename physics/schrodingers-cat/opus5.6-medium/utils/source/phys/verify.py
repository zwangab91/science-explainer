# First-principles checks for every number/picture in the Schrodinger's cat film
import numpy as np
h=6.62607015e-34;hb=h/2/np.pi;k=1.380649e-23;u=1.66053907e-27;c=2.99792458e8;R={}
print('--- 1. The atom: P(undecayed)=exp(-ln2 t/T). 50:50 at one hour if T(any decay)=1h')
for t in(0,.25,.5,1):print(f'  t={t:4} h  not decayed {2**-t:.3f}  decayed {1-2**-t:.3f}')
print('--- 2. Air striking the cat: flux n v/4')
T=293;P=101325;n=P/k/T;m=28.97*u;v=np.sqrt(8*k*T/np.pi/m);J=n*v/4
for M in(3,4,5):
    A=.1*M**(2/3);print(f'  {M} kg cat: skin area {A:.3f} m2 (Meeh k=10), hits/s {J*A:.2e}, hits per ns {J*A*1e-9:.2e}')
print(f'  n={n:.3e} v={v:.0f} m/s flux={J:.2e}; thermal wavelength of N2 {h/np.sqrt(2*np.pi*28*u*k*T)*1e12:.0f} pm << cm: one hit fully resolves which pose')
print('--- 3. Heat radiation alone (cat in a perfect vacuum)')
Ts=305;Nph=2*2.404/( (2*np.pi)**2)*(k*Ts/hb)**3/c**2/1.0*1.0
Nph=1.202*2/(4*np.pi**2)*(k*Ts)**3/(hb**3*c**2);print(f'  photons/m2/s {Nph:.2e} (check sigma_Q T^3 {1.5205e15*Ts**3:.2e}); from 0.25 m2: {Nph*.25:.2e}/s; peak wavelength {2.898e-3/Ts*1e6:.1f} um << cat')
print('--- 4. Molecule stripes: C70, v=117 m/s, two openings, far screen')
mC=70*12.011*u;vm=117;lam=h/mC/vm;d=1e-6;L=1.25;print(f'  lambda={lam*1e12:.2f} pm, spacing lambda L/d={lam*L/d*1e6:.2f} um')
# numerical Fresnel-Kirchhoff vs the gaussian-beam formula used in the shader
w0=.16e-6;x0=np.linspace(-2e-6,2e-6,8001);X=np.linspace(-25e-6,25e-6,1201)
src=lambda s:np.exp(-(x0-s)**2/w0**2)
pr=lambda s:np.array([np.trapezoid(src(s)*np.exp(1j*np.pi*(x-x0)**2/lam/L),x0) for x in X])
p1,p2=pr(d/2),pr(-d/2);I=abs(p1+p2)**2
zR=np.pi*w0**2/lam;q=1+1j*L/zR
g=lambda s:np.exp(-(X-s)**2/(w0**2*q))/np.sqrt(q);G=abs(g(d/2)+g(-d/2))**2
print(f'  max |numeric-formula|/peak = {np.max(abs(I/I.max()-G/G.max())):.1e}')
pk=X[1:-1][(I[1:-1]>I[:-2])&(I[1:-1]>I[2:])];print('  measured spacing',np.diff(pk).mean()*1e6,'um')
Icl=abs(p1)**2+abs(p2)**2;print('  either/or sum has',((Icl[1:-1]>Icl[:-2])&(Icl[1:-1]>Icl[2:])).sum(),'maximum; flat centre, no stripes')
print('--- 5. Gas and fading stripes: Hornberger et al. 2003 eqs 5-6, methane')
C6=3.3e-3*1.602e-19*1e-54;vg=np.sqrt(2*k*300/(16.04*u));s=(C6**.4/hb**.4)*vg**.6/vm*(8.4946+1.6989*vm**2/vg**2);p0=k*300/(2*.22*s)
print(f'  sigma_eff={s*1e18:.0f} nm2, p0={p0/100*1e6:.2f}e-6 mbar (paper fig. 3: ~0.8 for methane)')
for p in(0,.6,1.2,2.4):print(f'  p={p}e-6 mbar contrast factor {np.exp(-p/(p0/100*1e6)):.2f}')
print('  entangling check: rho_S off-diagonal = 1/2 <E2|E1>;')
for ov in(1,.5,0):
    a=np.array([1,0]);b=np.array([ov,np.sqrt(1-ov**2)]);psi=np.stack([a,b])/np.sqrt(2);rho=psi@psi.T;print(f'    overlap {ov}: diag {np.diag(rho)}, off {rho[0,1]:.3f}  -> visibility {2*rho[0,1]:.2f}')
print('--- 6. Sodium clusters 2026: 7000 atoms*22.99 =',7000*22.99/1e3,'kDa; path separation >= grating period 133 nm / 8 nm =',133/8)
