"""First-principles checks for every quantitative claim and visual in the general relativity film."""
from mpmath import mp,mpf,sqrt,quad,asin,sin,cos,pi,findroot,log,ellipk
import numpy as np
from scipy.integrate import solve_ivp
mp.dps=45
c=mpf(299792458);G=mpf('3.986004418e14');Re=mpf(6371000);rs=2*G/c**2;yr=mpf('365.25')*86400
print('1. APPLE: radial geodesic in Schwarzschild vs Newton, drop h=3 m')
h=mpf(3);r0=Re+h;f=lambda r:1-rs/r
# dr/dtau=-sqrt(f0-f)=-sqrt(rs(1/r-1/r0)); substitute r=r0-u^2 to remove the endpoint singularity
tau=quad(lambda u:2*sqrt(r0*(r0-u*u)/(rs*c**2)),[0,sqrt(h)])  # u^2=r0-r
g=G/Re**2;print('   g =',mp.nstr(g,6),' geodesic fall time',mp.nstr(tau,12),'s; sqrt(2h/g)',mp.nstr(sqrt(2*h/(G/(Re+h/2)**2)),12),'s')
print('2. MAP: static metric dtau^2=f dt^2-dl^2/c^2  <=>  dt^2=(dtau^2+dl^2/c^2)/f (Epstein metric).')
print('   Radius of the bend of a line of constant height = c^2/g =',mp.nstr(c**2/g,5),'m =',mp.nstr(c**2/g/(c*yr),4),'light-years')
R=c**2/g;T=sqrt(2*h/g);print('   straight tangent line of length cT meets a floor h lower: sqrt(R^2+(cT)^2)-R =',mp.nstr(sqrt(R**2+(c*T)**2)-R,8),'m (h=3)')
def eps(gg=.05,h=1.,n=1):  # exaggerated field, c=1: geodesic of Epstein metric integrated directly vs GR energy equation
    F=lambda l:1+2*gg*l
    # Epstein metric E=(dtau^2+dl^2/F)/F ; Hamiltonian H=F p^2/2+F^2 q^2/2
    def rhs(s,y):
        t,l,p,q=y;return [F(l)*p,F(l)**2*q,0,-(gg*p*p+2*gg*F(l)*q*q)]
    p=1/np.sqrt(F(h));S=solve_ivp(rhs,[0,40],[0,h,p,0],rtol=1e-12,atol=1e-13,events=lambda s,y:y[1],dense_output=True)
    te=S.t_events[0][0];taue=S.y_events[0][0][0]
    E2=F(h);l=lambda u:h-u*u
    from scipy.integrate import quad as Q
    tg=Q(lambda u:2*u/np.sqrt(E2-F(l(u))) if u>0 else 2/np.sqrt(2*gg),0,np.sqrt(h))[0];tt=Q(lambda u:np.sqrt(E2)/F(l(u))*(2*u/np.sqrt(E2-F(l(u))) if u>0 else 2/np.sqrt(2*gg)),0,np.sqrt(h))[0]
    print('   strong-field test: straightest line on map gives (own time, far time) =',round(taue,8),round(te,8),'; GR free fall gives',round(tg,8),round(tt,8))
eps()
print('3. PHONE: at rest a = GM/r^2/sqrt(1-rs/r) =',mp.nstr(g/sqrt(f(Re)),8),'m/s^2 outward; free fall 0. Tidal difference across a 3 m room:',mp.nstr(2*G/Re**3*3,3),'m/s^2')
print('4. GLOBE: gap between two meridians 40 deg apart ~ cos(latitude): 0->',1.0,' 45->',round(float(cos(pi/4)),3),' 90->0; each meridian is a great circle (geodesic)')
print('5. CLOCKS: g dh/c^2 for 33 cm =',mp.nstr(mpf('9.8')*mpf('.33')/c**2,3),' measured (4.1+-1.6)e-17 (Chou 2010)')
a=mpf(26561750);LG=mpf('6.969290134e-10');grav=(LG-G/(a*c**2))*86400e6;sp=(-G/(2*a*c**2))*86400e6
print('6. GPS: gravity',mp.nstr(grav,4),' speed',mp.nstr(sp,4),' net',mp.nstr(grav+sp,4),'us/day; factory 10.23 MHz ->',mp.nstr(mpf('10.23')*(1-(grav+sp)/86400e6),13),'MHz; Earth angular radius from orbit',mp.nstr(asin(mpf(6378137)/a)*180/pi,4),'deg')
Ms=mpf('1.32712440018e20');rS=2*Ms/c**2;Rs=mpf('6.957e8')
def defl(b0,rs):  # exact: closest approach r0
    u0=1/b0
    # u=u0(1-x^2): (du/dphi)^2 = u0^2(1-rs u0)-u^2(1-rs u)
    def integ(x):
        w=1-x*x;return 2/sqrt((2-x*x)-rs*u0*(1+w+w*w))  # u=u0*w, factor x^2 cancelled by hand
    return 2*quad(integ,[0,mpf('.5'),1])-pi
d=defl(Rs,rS)*180*3600/pi;print('7. LIGHT: exact null geodesic grazing the Sun bends',mp.nstr(d,6),'arcsec; half of it (time part only) =',mp.nstr(d/2,4))
for n,dd in [('kappa2 Tau',1.99),('HD 28226',1.90),('kappa1 Tau',2.35),('HD 27742',3.39),('upsilon Tau',4.30),('72 Tau',5.13),('56 Tau',5.55)]:print(f'     {n}: {float(d)/dd:.2f}"',end='')
print()
# shader integrator check: critical impact parameter
def cap(b):
    p=np.array([-15.,b,0]);v=np.array([1.,0,0]);
    H=np.cross(p,v);h2=H@H
    for i in range(3000):
        r=np.linalg.norm(p)
        if r<1:return True
        if r>32 and p@v>0:return False
        dt=min(max((r-.9)*.13,.02),1.4)
        v1=v-1.5*h2*p/r**5*dt*.5;p=p+v1*dt;r1=np.linalg.norm(p);v=v1-1.5*h2*p/r1**5*dt*.5
    return True
lo,hi=2.,3.5
for _ in range(30):
    m=(lo+hi)/2
    if cap(m):lo=m
    else:hi=m
rob=15.
# start at finite distance: asymptotic b from conserved quantities
r=np.hypot(15,lo);n_t=lo*1/ r; vr=np.sqrt(1-n_t**2);b=lo/np.sqrt(vr**2+(1-1/r)*(lo/r)**2)
print('8. BLACK HOLE: film ray tracer captures light inside b =',round(b,4),'rs; exact 3*sqrt(3)/2 =',round(1.5*3**.5,4),'. Inner edge of disk = 3 rs (last stable orbit); orbital speed there',round((.5/2)**.5,3),'c')
