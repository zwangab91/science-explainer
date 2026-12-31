c=299792458.;c2=c*c;u=931.49410242
Q=.25*4186*75;print('tea heat kJ',Q/1e3,'mass ng',Q/c2*1e12,'red cells @97pg',Q/c2*1e15/97)
print('1 g: J',1e-3*c2,'GWh',1e-3*c2/3.6e12,'US homes(10,791 kWh, EIA 2022)',1e-3*c2/3.6e6/10791)
print('burning petrol frac: fuel only',46e6/c2,' with oxygen',46e6/4.5/c2)
H=1.00782503190;He=4.00260325413;print('4H->He frac',(4*H-He)/(4*H))
L=3.828e26;M=1.9884e30;print('sun kg/s',L/c2,'lost frac at today L over 4.57 Gyr',L/c2*4.57e9*3.15576e7/M)
d=27.9769265344+1.0086649159-28.9764946643;print('Si28+n-Si29 MeV',d*u,'(gamma: 8.4736 MeV)')
print('valence quark share of proton',(2*2.16+4.70)/938.272,'neutron',(2.16+2*4.70)/939.565)
print('nucleon share of body mass ~',1-1/1836./1.8)
# light in an accelerating box (Rindler frame, 1D pulse, exact). rear wall at X=c2/a, front at X+L.
import math
for g in (1e-3,1e-4,1e-5):           # g = aL/c^2, units c=L=E=1 with E measured at the rear
    Xr=1/g;Xf=Xr+1
    T=2*Xr*math.log(Xf/Xr)           # round trip, rear-clock time
    Er=1.;Ef=Er*Xr/Xf                # gravitational/Doppler shift
    imp_r=2*Er; imp_f=2*Ef*1.0       # tap = 2E/c, locally measured
    # per unit rear time. A force F at the front is carried by the wall to the rear as F*Xf/Xr; front clock runs Xf/Xr fast
    Fr=imp_r/T; Ff=imp_f/(T*Xf/Xr)*(Xf/Xr)
    Emean=2*sum(Er*Xr/(Xr+ (k+.5)/20000)/( (Xr+(k+.5)/20000)/Xr) for k in range(20000))/20000/T*1.0
    print('aL/c2',g,'net push-back / (E a/c^2) =',(Fr-Ff)/(Er*g))
