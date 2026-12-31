import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src'))
"""Checks the film's renderer (libns.so) against independent physics (physics.py)."""
from physics import *;from eng import *;import film
from tl import *
ok=lambda n,a,b,tol:print(('PASS' if abs(a-b)<=tol else 'FAIL'),n,'renderer/film',round(a,5),'independent',round(b,5))
rs=2*G*1.4*Ms/c**2
ok('Schwarzschild radius m',RS,rs,.01)
lib.table(12000.,12000.,RS)
for a in(10,40,70,85,89.5):ok(f'sky angle seen at {a} deg',math.degrees(lib.q_sky(math.radians(a))),math.degrees(psi_ode(12000.,rs,math.radians(a))),2e-3)
ok('fraction of sky',(1-math.cos(lib.q_sky(lib.crit())))/2,(1-math.cos(psi_out(12000.,rs,math.pi/2)))/2,1e-3)
ok('height of a true-horizon star, deg',90-math.degrees(lib.q_inv(math.pi/2)),20.058,.01)
lib.table(12000+1.7*math.sqrt(1-rs/12000),12000.,RS);ok('horizon dip at 1.7 m, deg',math.degrees(lib.crit())-90,math.degrees(math.sqrt(2*1.7/20107.26)),2e-3)
# outside: same path run backwards. camera at 160 km, hit angle by independent ODE
b=5000.;f=1-rs/160000;al=math.pi-math.asin(b*math.sqrt(f)/160000);lib.table(160000.,12000.,RS)
s=solve_ivp(lambda p,y:[y[1],-y[0]+1.5*rs*y[0]**2],(0,3),[1/160000,math.sqrt(1/b**2-(1-rs/160000)/160000**2)],rtol=1e-12,atol=1e-20,events=[lambda p,y:y[0]-1/12000.]);ok('surface point seen from outside, rad',lib.q_sur(al),s.t_events[0][0],1e-5)
# squeezed star
for x in(1.3,1.05,1.01):lib.table(x*RS,x*RS,RS);ok(f'sky half-angle at R={x} rs',math.degrees(lib.crit()),math.degrees(math.asin(1.5*math.sqrt(3)*math.sqrt(1-1/x)/x)),.02)
# diagram path: tangent at eye and far direction
al=lib.table(12000.,12000.,RS) or lib.q_inv(math.radians(104));P=film.path_in(12000.,RS,al,film.KM,2e5,-1);x,y=P[-1];x0,y0=P[-9];ok('diagram: far direction of the hidden star',math.degrees(math.atan2(-(x-x0),-(y-y0))),104,.1)
x,y=P[1];ok('diagram: arrival angle at the eye',math.degrees(math.atan2(-(x-960),(800-300)-y)),math.degrees(math.atan(math.tan(al)/math.sqrt(1-rs/12000))),.2) # drawn in Schwarzschild r: slope is stretched by 1/sqrt(1-rs/R)
# hot spot: brightest phase must be when it faces us
import film as F
k=dict(mode=1,cy=F.RCF,fov=.6,sptheta=-F.INC);best=[]
for ph in np.linspace(0,1,41):
    v=(math.sin(math.radians(50)),0,math.cos(math.radians(50)));q=proj(v,W=1000,H=1000,rot=2*math.pi*ph+math.pi/2,**k);best.append((math.hypot(q[0]-500,q[1]-500) if q else 1e9,ph))
ph,f_,g_=F.curve();ok('spot nearest the middle at phase',min(best)[1]%1,float(ph[np.argmax(f_)])%1,.03);print('PASS' if max(b[0] for b in best)<1e9 else 'FAIL','spot visible at every phase; dimmest',round(f_.min(),3),'of peak; without bending dark for',round((g_==0).mean(),2),'of the turn')
g=1.594e12;ok('fall time us',1.12,math.sqrt(2/g)*1e6,.005);ok('ageing 10 y',12.352,10/math.sqrt(1-rs/12000),.002)
