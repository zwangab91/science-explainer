import numpy as np
from scipy.optimize import brentq
b=.8;g=1/np.sqrt(1-b*b);D=4;T=2*D/b
print('gamma',g,'T',T,'tau',T/g,'doppler',np.sqrt((1-b)/(1+b)),np.sqrt((1+b)/(1-b)))
x=lambda t:b*t if t<T/2 else b*(T-t)
tau=lambda t:t/g
A=[brentq(lambda t:t-x(t)-n,0,T+1) for n in range(1,11)]  # Ben's flash n meets Ada
print("Ben's flashes reach Ada at her age",[round(tau(t),4) for t in A])
print("Ada's flashes reach Ben at his year",[round(n*g+x(n*g),4) for n in range(1,7)])
# independent route: Lorentz-transform events into Ada's outbound frame, check slow-clock symmetry
def L(t,x,v):q=1/np.sqrt(1-v*v);return q*(t-v*x),q*(x-v*t)
print("Ada at turn in Earth frame (5,4) -> her outbound frame",L(5,4,b)); print("Ben's reading when Ada (outbound frame) says 3:",3/g)
print("jump of 'now on Earth' at turn:",5-b*4,5+b*4)
# light clock in Earth's frame, height 3 light-years
print('light clock slant',np.hypot(4,3),'ship',b*5)
# bend slider
for v in(0,.2,.4,.6,.8,.9,.95,.98):print(v,round(10*np.sqrt(1-v*v),3),end=' | ')
# integrate proper time for finite smooth turn
print()
yr=365.25*86400;c=299792458.
for days in(1,30,365.25):
    a=2*np.arctanh(b)/(days*86400)*c; at=a/c*yr # per yr
    # earth time of turn 2*sinh(eta)/a ; proper 2 eta/a
    te=2*np.sinh(np.arctanh(b))/at; ta=2*np.arctanh(b)/at; dx=2*(np.cosh(np.arctanh(b))-1)/at/1
    # coast legs so farthest point is 4 ly
    dxh=(np.cosh(np.arctanh(b))-1)/at; tc=(D-dxh)/b
    print(f'turn {days} d: accel {a/9.80665:.0f} g, Earth {2*tc+te:.3f}, Ada {2*tc/g+ta:.3f}')
# comfortable 1 g all the way (accelerate/brake each half), 4 ly
at=9.80665/c*yr; d=D/2; t=np.sqrt(d*d+2*d/at); ta=np.arccosh(1+at*d)/at; print('1g trip: Earth',4*t,'Ada',4*ta,'vmax',at*t/np.sqrt(1+(at*t)**2))
G=29.327;print('muon beta',np.sqrt(1-1/G**2),'life',2.197*G,'ratio',G,'laps',np.sqrt(1-1/G**2)*c*64.4e-6/(2*np.pi*7))
# colour of a receding Earth
print('visible 400-700 nm was emitted at',400/3,700/3)
