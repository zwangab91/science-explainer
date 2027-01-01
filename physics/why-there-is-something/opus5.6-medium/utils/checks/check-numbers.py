import numpy as np
from scipy.special import zeta
from scipy.integrate import quad
eta=6.12e-10; nB_s=eta/7.04   # Cline 2006 eq 1.4
z3=zeta(3)
n=lambda g:g*.75*z3/np.pi**2      # n/T^3 massless fermion
def nm(g,m,T): return g/(2*np.pi**2)*quad(lambda p:p*p/(np.exp(np.hypot(p,m/T))+1),0,60)[0]
for T,gs in((160,52),(200,61),(300,68),(500,72),(1000,75),(5000,86)): # MeV, g*s (Husdal 2016 / lattice EOS, approx)
    s=2*np.pi**2/45*gs
    nqb=sum(nm(6,m,T) for m in(2.2,4.7,95,1270,4180))
    ex=3*nB_s*s
    print(f"T={T} MeV: excess quarks per billion antiquarks = {ex/nqb*1e9:.2f}, one per {nqb/ex/1e6:.0f} million")
# today
ng=2*z3/np.pi**2*(2.7255*8.617e-5/1.9733e-5)**3 # /cm3
print('photons/cm3',ng,'baryons per m3',ng*1e6*eta,'photons per baryon',1/eta/1e9,'billion')
# sand
d=.5;pack=.60;V=1e9*np.pi/6*d**3/pack;print('1e9 grains: ',V/1e6,'litres, cube side m',(V/1e9)**(1/3))
# symmetric universe leftover
print('symmetric leftover ratio to real',1e-20/6e-10, 'mass of vis. universe baryons->')
Mb=.0224*1.878e-26*4/3*np.pi*(46.5e9*9.461e15)**3;print('baryon kg',Mb,'Msun',Mb/2e30,'symmetric leftover Msun',Mb/2e30*1e-20/6e-10)
