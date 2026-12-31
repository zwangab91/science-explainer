# Checks every number shown or spoken in "The Equivalence Principle"
import numpy as np
g,c=9.81,299792458.
a=3.5;th=np.degrees(np.arctan(a/g));print(f'car: a={a} m/s^2 leans charm and balloon {th:.2f} deg; same as a {100*a/g:.0f}% hill; total weight in the car {np.hypot(a,g)/g:.3f} g, on the hill 1 g (6% apart)')
# balloon in an accelerating box: static equilibrium from forces on it (buoyancy = -rho V g_eff, weight, string)
rho,V,m=1.2,4/3*np.pi*.14**3*1.12,.0032+.17*4/3*np.pi*.14**3*1.12;ge=np.array([-a,-g]);F=-rho*V*ge+m*ge;print(f'  force on balloon beyond its string points {np.degrees(np.arctan2(F[0],F[1])):.2f} deg FORWARD of vertical, {np.linalg.norm(F)/g*1000:.1f} g-force of lift')
# full transient, independent integrator, compare with phys.js
from scipy.integrate import solve_ivp
A=lambda t:a*min(1,t/.45);w2=(1.2*V-m)/(m+.6*V);L=.66
s=solve_ivp(lambda t,y:[y[1],w2*(-g*np.sin(y[0])+A(t)*np.cos(y[0]))/L-1.5*y[1]-1.2*y[1]*abs(y[1])],(0,12),[0,0],rtol=1e-9,dense_output=True)
print('  balloon lean (deg, forward) at 0.4,0.8,1.0,2,4,12 s:',np.round(np.degrees(s.sol([.4,.8,1,2,4,12])[0]),1))
R=6371e3
for h in(400e3,420e3):print(f'station at {h/1e3:.0f} km: gravity {100*(R/(R+h))**2:.1f}% of ground')
eta,st,sy=-1.5e-15,2.3e-15,1.5e-15;sg=np.hypot(st,sy);print(f'MICROSCOPE: eta={eta}+-{sg:.2e}');import fall
d=.5*g*(3/c)**2;print(f'light across 3 m room: drop {d:.2e} m; proton diameter {2*.8409e-15:.2e} m; ratio {d/(2*.8409e-15):.2f}')
print(f'Sun-grazing bend {np.degrees(4*1.32712440018e20/(c**2*6.957e8))*3600:.2f} arcsec (half of it, 0.88, from this argument alone)')
print(f'22.5 m tower: one-way g h/c^2 = {g*22.5/c**2:.2e}; up-down difference {2*g*22.5/c**2:.2e}');print(f'head vs feet, 1.7 m: {g*1.7/c**2:.2e} = {g*1.7/c**2*80*3.156e7*1e9:.0f} ns over 80 years')
X=1;gh=.25;print('film clocks: exact accelerating-frame ratio 1/(1+gh/c^2) =',1/(1+gh))
# numerical check of ratio by light rays in the inertial frame
Xf=1/gh;Xt=Xf+1;P=.5;em=[n*P/Xt for n in range(9)];rec=[]
for e in em:
    x,t=Xt*np.cosh(e),Xt*np.sinh(e);u=x+t  # ray moving down: x+t constant; floor x+t = Xf e^eta
    rec.append(Xf*np.log(u/Xf))
print('  ray-traced arrival spacing / sent spacing:',np.round(np.diff(rec)/P,4))
r=np.array([152,111]);print('tide: apples 1/r convergence: separation shrinks to',round(111/152,2),'; box width',30*63.71,'km')
