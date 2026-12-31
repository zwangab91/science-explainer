"""Recalculate the numbers spoken or shown in the Olbers' Paradox film. Run: python3 check_numbers.py"""
import math
c=2.998e8;h=6.626e-34;k=1.381e-23;sb=5.670e-8
Rs=6.957e8;Ls=3.828e26;Ts=5772;AU=1.496e11;ly=9.461e15;Mpc=3.0857e22;yr=3.156e7
A=math.pi*Rs**2
print("1. LAYERS: window opening 656.6 x 656.9 px, first star radius 170 px")
f1=math.pi*170**2/(656.6*656.9)
for n in(1,2,4,17,18):print(f"   {n:2d} layers: average cover for randomly placed stars {100*(1-(1-f1)**n):.0f}%")
print("2. HOW FAR UNTIL A LINE OF SIGHT MEETS A STAR: 1/(area of star discs per volume)")
for nm,W in(("all starlight made, 1.6e35 W/Mpc3 (Driver 2008)",1.6e35),("starlight escaping dust, 0.9e35",0.9e35)):
    j=W/Ls
    for T,t in((Ts,"all stars at the Sun's temperature"),(4500,"cooler real mix, about 4,500 K")):
        lam=Mpc**3/(j*A*(Ts/T)**4)/ly;print(f"   {nm}: {j:.1e} Suns/Mpc3; {t}: mean {lam:.1e} ly, 99% of gaps closed at {lam*math.log(100):.1e} ly")
lam=1e25;age=13.8e9
print("   share of sky covered by a distance d, 1-exp(-d/1e25 ly):",", ".join(f"{d:.0e} ly: {100*(1-math.exp(-d/lam)):.0f}%" for d in(1e24,3e24,1e25,2.3e25,7e25)))
print("3. BRIGHTNESS")
Om=math.pi*(Rs/AU)**2;print(f"   Sun covers {Om:.2e} sr; a full half-sky of Sun surface / overhead Sun = {math.pi/Om:,.0f}")
B=133000/Om;print(f"   Sun disc luminance above the air: {B:.2e} cd/m2")
for nm,lux in(("full Moon 0.25 lux",.25),("midday 100,000 lux",1e5)):
    f=lux/(math.pi*1.96e9);print(f"   {nm}: covered share {f:.1e}, reached at {f*lam:.1e} ly")
F=sb*Ts**4;print(f"   flux from a full half-sky {F/1e6:.0f} MW/m2; time to boil off 2.7 km of ocean {2.7e6*2.6e6/F/3600:.0f} hours; final temperature {Ts} K (rock boils near 2,500 to 3,500 K)")
print("4. STEP INTO THE FOREST")
for L in(3e24,1e25):
    w=.75*L/age;print(f"   distance {L:.0e} ly: 0.75 m step scales to {w/AU:,.0f} AU = {w/AU/30.07:.0f} x Neptune; stars (1.2e13 yr) end {L/1.2e13:.1e} times too soon")
print("5. AFTERGLOW")
T0=2.725;z1=1090
for s in(1,3,358,1090):print(f"   stretched x{s}: T {T0*z1/s:.1f} K, strongest at {2.898e-3/(T0*z1/s)*1e3:.4g} mm")
Tf=T0*z1;print(f"   unstretched 2,970 K sky: {math.pi/Om*(Tf/Ts)**4:,.0f} times the heat of overhead sunlight")
def planck_vis(T):
    s=0
    for nm in range(400,701,5):
        l=nm*1e-9;V=math.exp(-.5*((nm-556)/42)**2);s+=V/l**5/math.expm1(h*c/(l*k*T))
    return s
r=planck_vis(Tf)/planck_vis(Ts);print(f"   the same sky to the eye: {r:.4f} of the Sun's surface brightness, so about {math.pi/Om*r:,.0f} times daylight")
print("6. THE SAME NIGHT IN MICROWAVES: brightness of ground (290 K) against the Big Bang glow (2.725 K)")
x=lambda nu,T:1/math.expm1(h*nu/(k*T))
for nm,nu in(("7.35 cm (4.08 GHz, Penzias and Wilson)",4.08e9),("1 cm",3e10),("1.9 mm (strongest per unit of frequency)",160e9),("1.06 mm (strongest per unit of wavelength)",c/1.06e-3)):
    sky=x(nu,T0);print(f"   {nm}: land/sky with land emissivity 0.9: {.9*x(nu,290)/sky:,.0f}; lake at emissivity 0.5: {.5*x(nu,280)/sky:,.0f}; air that blocks 10%: {.1*x(nu,270)/sky:,.0f}")
