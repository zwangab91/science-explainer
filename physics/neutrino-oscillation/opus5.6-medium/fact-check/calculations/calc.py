import numpy as np
from scipy.linalg import expm
s12,s23,s13,d=.308,.470,.02215,np.radians(212)
def Um(s12,s23,s13,d):
    c=lambda s:np.sqrt(1-s);s=np.sqrt
    e=np.exp(1j*d)
    # PDG explicit
    c12,c23,c13,S12,S23,S13=c(s12),c(s23),c(s13),s(s12),s(s23),s(s13)
    return np.array([[c12*c13,S12*c13,S13/e],[-S12*c23-c12*S23*S13*e,c12*c23-S12*S23*S13*e,S23*c13],[S12*S23-c12*c23*S13*e,-c12*S23-S12*c23*S13*e,c23*c13]])
hbarc=1.973269804e-10 # eV km  (1.97327e-7 eV m)
GF=1.1663787e-23 # eV^-2
def H(U,d21,d31,E,ne): # E in eV, ne mol/cc -> 1/km
    h=U@np.diag([0,d21,d31])@U.conj().T/(2*E)
    n=ne*6.02214076e23*(1.973269804e-5)**3 # eV^3
    h=h+np.diag([np.sqrt(2)*GF*n,0,0]);return h/hbarc
for name,(a,d21) in{'NuFIT':(.308,7.49e-5),'film':(.3036,7.388e-5)}.items():
    U=Um(a,s23,s13,d);d31=2.513e-3
    for L in(9,117,226,295,346,606):
        psi=expm(-1j*H(U,d21,d31,.6e9,1.3)*L)@np.array([0,1,0]);print(name,L,(abs(psi)**2).round(3))
    Ls=np.arange(500,720);P=[abs(expm(-1j*H(U,d21,d31,.6e9,1.3)*L)[1,1])**2 for L in Ls];print('return',Ls[np.argmax(P)],max(P))
    r=np.linspace(0,1,1001);ne=np.minimum(245*np.exp(-10.54*r),102);w=r**2*np.exp(-(r/.044)**2);w/=w.sum()
    for E in(.3e6,.862e6,1.44e6,6e6,8e6,10e6,12e6):
        W=np.array([abs(np.linalg.eigh(H(U,d21,d31,E,n))[1][0])**2 for n in ne]);wt=(w[:,None]*W).sum(0);S=(abs(np.linalg.eigh(H(U,d21,d31,E,0))[1])**2)@wt;print(name,'Sun',E/1e6,S.round(3))
n=615e6/165.83*4*.2424*6.02214e23
print('per day/SNU',n*1e-36*86400,[round(n*1e-36*86400*x,2) for x in(2.56,7.6,8.46)],'two days',2*n*1e-36*86400*2.56)
print('4850 ft miles',4850/5280,'6800',6800/5280,'295 km mi',295/1.609344,'12 m ft',12/.3048,'t ms',295/299.792458,'depth km',295**2/8/6371, 'mi',295**2/8/6371/1.609)
print('SNO',1.76/5.05,1.76/5.09,'e/nu',510999/.45, 'all solar / B8',6.5e10/5.05e6)
from math import *
# destination point 606 km along Tokai->Kamioka
def rad(*a):return[radians(x) for x in a]
la1,lo1,la2,lo2=rad(36.4662,140.6069,36.4256,137.3105);dl=lo2-lo1
br=atan2(sin(dl)*cos(la2),cos(la1)*sin(la2)-sin(la1)*cos(la2)*cos(dl));D=606/6371
la=asin(sin(la1)*cos(D)+cos(la1)*sin(D)*cos(br));lo=lo1+atan2(sin(br)*sin(D)*cos(la1),cos(D)-sin(la1)*sin(la));print('606 km point',degrees(la),degrees(lo))
