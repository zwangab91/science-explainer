import numpy as np
c=2.99792458e8;e=1.602176634e-19;NA=6.02214076e23;me=.51099895;mp=938.272
# potassium-40: activity per gram of natural K, positron branch
lam=np.log(2)/(1.248e9*3.15576e7);A=lam*NA*1.17e-4/39.0983
print('K activity Bq/g',A)
for br,n in((1.12e-5*.8928,'Engelkemeir 1962'),(4.6e-6,'theory + KDK 2023')):
    print(n,'BR',br,'banana (0.42 g K): one per',1/(A*.42*br)/3600,'h ; body (140 g K): one per',1/(A*140*br),'s')
T=1.5045-2*me+0;print('K40 beta+ endpoint MeV',T-0) # Q_EC 1.5044
def rng(T):return .412*T**(1.265-.0954*np.log(T))*10 # Katz-Penfold mm water
print('max range mm',rng(T),'at mean ~0.2 MeV',rng(.2))
B=1.5
for E in(63.,23.):
    p=np.sqrt((E+me)**2-me**2);r=p*1e6*e/c/(e*B);print('positron',E,'MeV r=',r*100,'cm')
for r in(.05,):
    p=.299792458*B*r*1000;K=np.sqrt(p*p+mp*mp)-mp;print('proton at r=5 cm: p',p,'MeV/c, KE',K,'MeV (Anderson: 0.3)')
m=.12;print('banana + antibanana Mt',2*m*c**2/4.184e15)
N=4e8*8760;print('CERN year antiprotons',N,'J with partners',2*N*mp*1e6*e,'=> 100 W for s',2*N*mp*1e6*e/100,' (40 W:',2*N*mp*1e6*e/40)
