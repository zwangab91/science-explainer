import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
z3=1.2020569
T0=2.7255*8.617333e-5; hc=1.973269804e-5
ng=2*z3/np.pi**2*(T0/hc)**3; eta=6.12e-10
print('photons/cm3',ng,'baryon/m3',ng*1e6*eta,'in 1.6 m box',4.096*ng*1e6*eta,4.096e6*ng)
# baryon density from Omega_b h2=0.02237
rho=0.02237*1.87834e-29; print('baryons/m3 from Planck',rho/1.6735e-24*1e6)
s0=2*np.pi**2/45*3.931*(T0/hc)**3
def nm(m,T): return 6/(2*np.pi**2)*quad(lambda p:p*p/(np.exp(np.hypot(p,m/T))+1),0,60)[0]
for T,g in((160,50),(175,57),(200,61),(500,72),(1000,76),(1e5,106.75)):
    ms=(2.2,4.7,95,1270,4180)+((173000,) if T>1e4 else ())
    nb=eta*ng/s0*(2*np.pi**2/45*g); print(T,'MeV',3*nb/sum(nm(m,T) for m in ms)*1e9,'per billion; time us',2.42/np.sqrt(g)/(T)**2*1e6)
print('sand litres',1e9*np.pi/6*.125/.6/1e6,'side',(1e9*np.pi/6*.125/.6/1e9)**(1/3))
print('asym share',50*(1+.0245))
# full three-flavour probability in matter
def U(d):
    s12,s13,s23=np.sqrt(.307),np.sqrt(.0220),np.sqrt(.56);c12,c13,c23=[np.sqrt(1-x*x) for x in(s12,s13,s23)];e=np.exp(-1j*d)
    return np.array([[c12*c13,s12*c13,s13*e],[-s12*c23-c12*s23*s13/e,c12*c23-s12*s23*s13/e,s23*c13],[s12*s23-c12*c23*s13/e,-c12*s23-s12*c23*s13/e,c23*c13]])
def P(d,anti,E=.6,L=295,rho=2.6,io=0):
    u=U(-d if anti else d);dm=np.diag([0,7.5e-5,2.51e-3 if not io else -2.48e-3]);H=u@dm@u.conj().T/(2*E)*1e-9
    V=(-1 if anti else 1)*7.63e-14*rho*.5; H=H.astype(complex);H[0,0]+=V
    # H eV^2/GeV -> eV
    S=expm(-1j*H*L*1e3/1.973269804e-7);return abs(S[0,1])**2
for n,d in(('0',0),('pi',np.pi),('-pi/2',-np.pi/2)): print('delta',n,'NO nu %.4f anti %.4f'%(P(d,0),P(d,1)),'IO nu %.4f anti %.4f'%(P(d,0,io=1),P(d,1,io=1)))
