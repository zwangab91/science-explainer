# Recalculate every number in "Euler's Formula" without using cos, sin or exp for the walk itself.
from math import cos,sin,exp,log,pi,hypot,atan2,degrees
def walk(k,T,n=200000):            # tiny steps with the rule: velocity = k times position, start at 1 (midpoint rule)
    z=1+0j;h=T/n
    for _ in range(n):m=z+h/2*k*z;z+=h*k*m
    return z
z=walk(1,1);print('walk out: 1 beat %.5f'%z.real,' 2 beats %.5f'%walk(1,2).real,' e*e %.5f'%(exp(1)**2))
print('walk in: 1 beat %.4f, 5 beats %.5f, never 0'%(walk(-1,1).real,walk(-1,5).real))
z=walk(1j,pi);print('walk around, pi beats: %.6f %+.6fi'%(z.real,z.imag),' distance stays %.6f'%abs(walk(1j,2)))
print('quarter turns: i*i =',1j*1j,' (-i)*(-i) =',(-1j)*(-1j),' 1*i points to',1j)
for n in(10,100,1000):
    z=1+0j
    for _ in range(n):z+=1j*z*pi/n
    print(n,'straight pieces end %.4f from the fire, at %.2f degrees'%(abs(z),degrees(atan2(z.imag,z.real))))
print('one straight step of 0.9 from distance 1: %.4f'%hypot(1,.9))
print('ln 2 = %.4f'%log(2),'; 2 to the power 3 by walking at that speed for 3 beats: %.4f'%walk(log(2),3).real)
a=complex(cos(40*pi/180),sin(40*pi/180));b=complex(cos(70*pi/180),sin(70*pi/180));c=a*b;print('40 then 70 degrees: %.4f'%degrees(atan2(c.imag,c.real)))
print('labels read from the film (t, shown) against the exact value:')
for t,s in((.04,1.041),(.81,2.248),(1,2.718),(1.66,5.259),(2,7.389),(.37,1.448),(.56,1.751),(1.5,4.482),(1.8,6.050)):print('  e^%.2f'%t,s,'%.3f'%exp(t),'ok' if abs(exp(t)-s)<.00051 else 'BAD')
for t,s in((.32,.726),(.77,.463),(1.23,.292)):print('  e^-%.2f'%t,s,'%.3f'%exp(-t),'ok' if abs(exp(-t)-s)<.00051 else 'BAD')
for t,x,y in((.70,.76,.64),(1.47,.10,.99),(2.24,-.62,.78),(3.01,-.99,.13)):print('  e^%.2fi'%t,x,y,'%.3f %.3f'%(cos(t),sin(t)),'ok' if abs(cos(t)-x)<.0051 and abs(sin(t)-y)<.0051 else 'BAD')
for x,y in((.65,.76),(.53,.85)):print('  cosine, sine labels',x,y,' squares add to %.3f'%(x*x+y*y))
z=walk(-.17+1j,2*pi);print('spiral (-0.17+i): after one lap the distance is %.3f'%abs(z),' at angle %.3f'%atan2(z.imag,z.real))
u=3.5;print('real speeds: circle %.2f m/s, runner at e squared %.2f m/s'%(u/2.6,u*exp(2)/2.6));print('mains arrow: 0.55 turns a second is %.0f to %.0f times slower than 50 to 60'%(50/.55,60/.55))
