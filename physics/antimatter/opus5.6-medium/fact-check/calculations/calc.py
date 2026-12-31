import math
NA=6.02214076e23;yr=3.15576e7
A=math.log(2)/(1.248e9*yr)*NA*1.17e-4/39.0983
print('Bq/g K',A,'banana .42g Bq',A*.42,'beta- antineutrinos/s',A*.42*.8928,'body',A*140*.8928)
for b in (1.0e-5,1.0e-5*1.0,4.6e-6,1.5e-5): print(b,'banana h',1/(A*.42*b)/3600,'body per min',A*140*b*60)
c=299792458.;e=1.602e-19
print('Mt',.24*c*c/4.184e15)
for N in (4e8*8760,4e8*5000,1e9*5000): print('J',2*N*1.50328e-10,'s @100W',2*N*1.50328e-12,'s@60W',2*N*1.50328e-10/60)
# tracks
for E in(63,23):
    p=math.sqrt((E+.511)**2-.511**2);print(E,'r cm',p/(299.792458*1.5)*100)
r=.0525;p=299.792458*1.5*r;print('proton KE',math.sqrt(p*p+938.272**2)-938.272)
# lead loss check: 63->23 MeV in 6 mm Pb: rad length .561cm, critical ~7.4 MeV; collision ~ 1.2*11.35*.6
print('mean radiative+collision loss factor',63*math.exp(-.6/.561), 'minus collision ~',1.3*11.35*.6)
