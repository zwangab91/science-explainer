import numpy as np
h=6.62607015e-34;k=1.380649e-23;m=86.909180*1.66053907e-27
lt=lambda T:h/np.sqrt(2*np.pi*m*k*T)
v=np.sqrt(3*k*300/m);print('vrms300',v,'mean',np.sqrt(8*k*300/np.pi/m),'lambda dB',h/m/v*1e9,'thermal300',lt(300)*1e9)
print('446mm/s ->',h/m/.446*1e9,'nm')
print('lth170',lt(170e-9)*1e9,'ratio .5nm',lt(170e-9)/.5e-9,'spacing 2.6e12',(2.6e18)**(-1/3)*1e9,'psd',2.6e18*lt(170e-9)**3,'2.612^1/3',2.612375**(1/3))
print('2^100',2**100,1/101)
# trap, exact
j=np.arange(1,6000);g=(j+1)*(j+2)/2
def nex(t,mu=0):return (g/np.expm1((j-mu)/t)).sum()
def tc(N):
    a,b=1,500
    for _ in range(60):
        c=(a+b)/2
        if nex(c)<N:a=c
        else:b=c
    return a
t=tc(2e5);hw=h*60/k*1e9;print('Tc hw',t,'nK',t*hw,'formula',.9405*2e5**(1/3))
for r in(1,.85,.72,.39):
    T=r*t;print(r,'nK',T*hw,'Z1 states',1/(1-np.exp(-1/T))**3,'f0',1-nex(T)/2e5,'boltz N0',2e5*(1-np.exp(-1/T))**3)
# JILA trap 1995
for N in(2e4,):
    f=120/8**(1/3)  # axial 120, radial 120/sqrt8 -> geo mean
    print('geo f',f,'Tc nK',.9405*N**(1/3)*h*f/k*1e9)
mNa=22.98977*1.66053907e-27
for d in(40e-6,96e-6,110e-6):print('fringe',d,h*.04/mNa/d*1e6)
# two bosons / N bosons counting
from itertools import product
print(len(set(tuple(sorted(x)) for x in product('HT',repeat=2))),101)
