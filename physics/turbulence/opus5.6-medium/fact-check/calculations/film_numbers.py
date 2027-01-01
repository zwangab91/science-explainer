# Recomputes the numbers the film says or shows. Plain Python, no packages.
from math import pi
day=86400; week=7*day
print('GRID POINTS')
L,U,nu=.07,.15,1e-6                      # stirred glass: 7 cm wide, 15 cm/s, water at room temperature
Re=L*U/nu; print(f'  stirred glass: Reynolds number {Re:,.0f}, points about Re^(9/4) = {Re**2.25:.2e}   (film: about a billion)')
for U2,nu2,w in((.15,4.7e-7,'hot tea, 60 C'),(.35,1e-6,'faster stirring, 35 cm/s')): print(f'    {w}: {(L*U2/nu2)**2.25:.1e}')
T=32768**3; print(f'  biggest turbulence run: 32,768^3 = {T:.3e}; airliner 1e16 / that = {1e16/T:.0f}   (film: about three hundred)')
print(f'  biggest fluid simulation of any kind, 2025: 2.0e14; 1e16 / that = {1e16/2e14:.0f}')
print(f'  cube edges, airliner : record : glass = 1 : {(T/1e16)**(1/3):.3f} : {(1e9/1e16)**(1/3):.4f}')
print('SWIRLS (Kolmogorov 1941: speed goes as size^(1/3))')
for k in(8,64): print(f'  {k} times smaller: speed x {k**(-1/3):.3f}; with the measured exponent 0.36 for typical speeds: {k**-.36:.3f}')
print('POUR')
dx,rj,V=.4375e-3,5.7,.35; r=rj*dx
print(f'  stream {2*r*1000:.1f} mm wide at 35 cm/s: {pi*r*r*V*1e6:.1f} ml/s, Reynolds number {2*r*V/1e-6:,.0f}; 1.25 s with soft start and stop (average flow 0.88): {pi*r*r*V*1e6*(1.25-.025-.125):.1f} ml')
print(f'  fall speed of a still stream with that speed at the surface: {V*V/(2*9.81)*1000:.0f} mm above the tea')
print(f'  sideways shift of the second pour: half a cell = {.5*dx*1000:.2f} mm   (film: a fifth of a millimeter, 0.2 mm)')
for Tc,rw in((20,998.2),(60,983.2),(80,971.8)): print(f'  milk at 5 C (1,034 kg/m3) in water at {Tc} C: {(1034/rw-1)*100:.1f}% heavier   (used: 3%)')
print('SPREADING WITHOUT MOTION: time = distance^2 / (2 D)')
hot=(333/293)*(1.002/.467)   # diffusion speeds up as temperature over stickiness: 20 C to 60 C
for n,D in(('salt',1.5e-9),('sugar (milk sugar, table sugar)',5.2e-10),('casein particles, measured at 20 C',2.2e-12)):
    w,d=(.035**2/2/D)/week,(.0875**2/2/D)/week
    print(f'  {n:35s} D {D:.1e} m2/s: across 3.5 cm {w:7.1f} weeks ({w/52.2:.1f} years), down 8.75 cm {d:7.1f} weeks ({d/52.2:.1f} years)')
print(f'  in tea at 60 C everything is about {hot:.1f} times quicker: casein across 3.5 cm {(.035**2/2/2.2e-12)/week/52.2/hot:.1f} years')
print('  a stricter measure, milk starting in the top or the middle of the glass: time for the unevenness to fall to 5% (three e-folds of the slowest pattern)')
for n,D in(('salt',1.5e-9),('sugar',5.2e-10),('casein particles',2.2e-12)):
    down,out=3*.0875**2/(pi**2*D),3*.035**2/(3.8317**2*D)
    print(f'    {n:17s} 20 C: down {down/week:7.1f} weeks, outward {out/week:6.1f} weeks;  60 C: down {down/week/hot:7.1f} weeks, outward {out/week/hot:6.1f} weeks')
print('PIPE'); print(f'  speeds: Reynolds numbers 4,500 / 500 = {4500/500:.0f} times; both sides of 2,040')
print('YEARS'); print(f'  from Reynolds (1883) to 2026: {2026-1883}; from Boussinesq (1877): {2026-1877}   (film: a century and a half)')
