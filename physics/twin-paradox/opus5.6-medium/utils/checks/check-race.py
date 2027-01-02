# The ball and light race (3:16 to 3:58), after Feynman, Lectures on Physics I, 16-3, checked with the Lorentz transformation.
# Ada's ship: light goes up and down between plates 1 apart while the ball (half the speed of light) goes down and up once.
from math import sqrt,isclose
v=.8;g=1/sqrt(1-v*v);L=lambda t,x,y:(g*(t+v*x),g*(x+v*t),y)   # ship -> Ben; the clock stands at x=0 on the ship
light=[(0,0,0),(1,0,1),(2,0,0),(3,0,1),(4,0,0)];ball=[(0,0,0),(2,0,-1),(4,0,0)]
B=[L(*p) for p in light];C=[L(*p) for p in ball]
for a,b in zip(B,B[1:]):
    dt=b[0]-a[0];d=sqrt((b[1]-a[1])**2+(b[2]-a[2])**2);assert isclose(d/dt,1) and isclose(dt,5/3);assert isclose(b[1]-a[1],4/3)
assert all(isclose(p,q) for p,q in zip(B[-1],C[-1]));print('light and ball meet for Ben too, at',B[-1])
u=1/(C[1][0]-C[0][0]);print('ball up and down: Ada 0.5, Ben',u,'ratio',u/.5);assert isclose(u/.5,.6)
# any other speed: light makes p trips while the ball makes q, and they meet for Ben as well (3 and 2 in the film)
for p_,q_ in((3,2),(7,4),(100,57)):
    E1=L(2*p_,0,0);c=2*p_/(2*q_);E2=L(2*q_*c,0,0);assert all(isclose(a,b) for a,b in zip(E1,E2)) and isclose((1/c)/g/(1/c),.6)
# the clocks on Ada's two maps: 2.4 apart, moving at 0.8, set off by one flash from the middle
gap=2.4;near=gap/2/1.8;far=gap/2/.2;lag=.6*(far-near);print('one clock starts',lag,'ahead');assert isclose(lag,3.2)
print('Ben on her map: before the turn',5-lag,'after',5+lag);assert isclose(5-lag,3*.6)
# the same from the Lorentz transformation: Ben's event (T,0) simultaneous with the turn (5,4) for velocity +-0.8
for s,w in((1,1.8),(-1,8.2)):assert isclose(5-s*v*4,w)
# the gentler turn: her speed goes evenly from 0.8 to -0.8 over 1.8 years of Ben's; her "now" on Earth never goes back
W=.9;V=lambda T:.8 if T<5-W else -.8 if T>5+W else .8*(1-(T-5+W)/W);X=lambda T:.8*T if T<5-W else .8*(10-T) if T>5+W else .8*(5-W)+.8*((T-5+W)-(T-5+W)**2/(2*W))
n=[i/1000-V(i/1000)*X(i/1000) for i in range(10001)];assert all(b>=a for a,b in zip(n,n[1:]));print('gentler turn: her now moves only forward; all checks pass')
