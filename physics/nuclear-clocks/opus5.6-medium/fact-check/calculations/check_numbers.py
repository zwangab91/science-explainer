"""Recalculate the numbers spoken or shown in the Nuclear Clocks film. Run: python3 check_numbers.py"""
import math
h=6.62607015e-34;e=1.602176634e-19;c=299792458.;yr=365.25*86400
nu=2020407384335e3;E=h*nu/e;yrs=lambda y:1/y/yr
print("1. THE STEP")
print(f"   2,020,407,384,335 kHz = {E:.4f} eV = {c/nu*1e9:.2f} nm")
print(f"   29,189.93 eV on a scale of 18 cm per step: {29189.93/E*.18:.0f} m = {29189.93/E*.18/330:.2f} Eiffel Towers of 330 m")
print(f"   electric energy change, K=5900+-2300: {5900*E/1e3:.0f} +- {2300*E/1e3:.0f} keV (Beeks: 49 +- 19); tower {5900*.18:.0f} m; 0.0099 % more tower gives {.0099*5900:.0f} % more step")
print("2. THE SEARCH")
w=.34*e/h;print(f"   2019 range 8.28 +- 0.17 eV: {w/1e12:.0f} THz wide = {w/1e5/1e6:.0f} million lines of 100 kHz = {w/1e5/yr:.1f} years for one second")
print(f"   true value sits {(nu-8.28*e/h)/1e12:+.1f} THz from the 2019 centre, inside +-{w/2e12:.0f}; and {E-8.338:+.3f} eV from the 2023 centre, inside +-0.024")
print("3. STADIUM AND PEA")
rn=5.756*math.sqrt(5/3);print(f"   atom 0.360 nm across, nucleus {2*rn:.1f} fm across: 250 m stadium gives {250e3*rn*1e-15/1.8e-10:.1f} mm")
print("4. PENDULUM, steel rod, 10 degrees warmer:",round(.5*11.5e-6*10*86400,1),"s a day slow")
print("5. AFTERGLOW, 630 s:",", ".join(f"{m} min {100*math.exp(-m*60/630):.0f}%" for m in(0.9,8,8.9)))
print("6. CLOCKS: years until one second of error")
for n,y in(("first caesium clock 1955, 1e-10",1e-10),("Hefei, 1.24e-13 after 10,000 s",1.24e-13),("Beijing, two crystals 2.8e-13",2.8e-13),("Vienna, different days 5e-13",5e-13),("strontium USTC 2026, 9.2e-19",9.2e-19),("aluminium NIST 2025, 5.5e-19",5.5e-19),("calcium 2026, 4.4e-19",4.4e-19),("lutetium 2026, two clocks agree to 5.7e-19",5.7e-19),("lutetium 2026, estimated total error 1.2e-19",1.2e-19)):print(f"   {n}: {yrs(y):,.3g}")
print(f"   Vienna day to day / lutetium pair agreement: {5e-13/5.7e-19:,.0f}; / lutetium estimated error: {5e-13/1.2e-19:,.0f}; / aluminium: {5e-13/5.5e-19:,.0f}")
print(f"   short-term steadiness, same averaging time: Vienna 3e-12 / lutetium pair 4.8e-16 = {3e-12/4.8e-16:,.0f}")
print(f"   better than 300 years: lutetium pair {yrs(5.7e-19)/300:.2g} times, aluminium {yrs(5.5e-19)/300:.2g}, lutetium estimated {yrs(1.2e-19)/300:.2g}")
print("7. VIENNA CRYSTAL")
s=(1.09,-.65,.62,-.58,.84);print(f"   spread of the five spots {max(s)-min(s):.2f} kHz (paper: up to 1.7); average {sum(s)/5:+.2f}; 1 kHz = 1 part in {nu/1e3/1e12:.2f} trillion; 294.7 K = {294.7-273.15:.1f} C")
rate=65e-12*.10/(h*nu);G=1e5;A=.0075;d=G/math.sqrt(3)/2;L=lambda f:A/(1+(2*f/G)**2);sl=(L(-d+1)-L(-d-1))/2
print(f"   photon noise limit from 65 pW, 10 % detection, 0.75 % dip, 100 kHz line: {1/math.sqrt(rate)/abs(sl)/nu:.1e} at 1 s (paper: 3e-12)")
print(f"   free cavity drift 0.2 Hz/s x 8 = {.2*8*86400/1e3:.0f} kHz a day")
