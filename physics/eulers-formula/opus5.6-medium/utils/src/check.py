"""Independent check of the film's mathematics. Writes check.txt."""
import numpy as np,json
o=[]
def rk(k,T,n=20000):
    z=1+0j;h=T/n
    for _ in range(n):
        a=k*z;b=k*(z+h/2*a);c=k*(z+h/2*b);d=k*(z+h*c);z+=h/6*(a+2*b+2*c+d)
    return z
o.append(f"walk z'=z, 1 beat {rk(1,1).real:.6f}, 2 beats {rk(1,2).real:.6f}, e*e {np.e**2:.6f}")
o.append(f"walk z'=-z, 1 beat {rk(-1,1).real:.6f}")
z=rk(1j,np.pi);o.append(f"walk z'=iz, pi beats: {z.real:.9f} {z.imag:+.1e}i")
z=rk(-.17+1j,5);w=np.exp(-.85)*np.exp(5j);o.append(f"spiral at t=5: error {abs(z-w):.1e}")
for n in(10,100,1000):
    z=(1+1j*np.pi/n)**n;o.append(f"{n} straight pieces: distance {abs(z):.6f}, formula {(1+np.pi**2/n**2)**(n/2):.6f}, angle {np.degrees(np.angle(z)):.3f}")
o.append(f"straight step of 0.9: {np.hypot(1,.9):.4f};  ln 2 = {np.log(2):.4f}")
s0,k0=1.5,4.2
def psi(x,t):
    b=t/(2*s0*s0);D=1+b*b;X=x-k0*t
    return D**-.25*np.exp(-X*X/(4*s0*s0*D))*np.exp(1j*(k0*x-k0*k0*t/2+X*X*b/(4*s0*s0*D)-.5*np.arctan(b)))
x=np.linspace(-9,11,4001);h=1e-3;dx=1e-3
for t in(-.5,.3,.6):
    r=1j*(psi(x,t+h)-psi(x,t-h))/(2*h)+.5*(psi(x+dx,t)-2*psi(x,t)+psi(x-dx,t))/dx**2
    o.append(f"electron wave at t={t}: largest misfit in Schrodinger's equation {abs(r).max():.1e} (terms up to {abs(k0*k0/2*psi(x,t)).max():.1f})")
E=json.load(open('events.json'));o.append(f"film's own path ends {[round(a[0],5) for a in E['legs']]}; walk takes {(E['key']['E1']-E['key']['E0'])/2.6:.6f} beats")
open('check.txt','w').write('\n'.join(o)+'\n');print('\n'.join(o))
