# independent checks: (1) light bending vs the exact integral, (2) edge radius, (3) red/blueshift of orbiting gas, (4) numbers in the script
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import ast
src=open('film.py').read();i=src.index('def path(');ns={'np':np};exec(src[i:src.index('BC=np.sqrt')],ns);path=ns['path']
def defl(b):
    r0=brentq(lambda r:r**3-b*b*(r-2),3,1e4);u0=1/r0
    g=lambda s:2*s/np.sqrt(max(1/b**2-(u0-s*s)**2*(1-2*(u0-s*s)),1e-300))
    return 2*quad(g,0,np.sqrt(u0),limit=400)[0]-np.pi
for b in(16.5,14,11.5,5.3565,5.24):
    p=path(b,-4000.,60000);
    # total swept angle from the drawn path between r=50 crossings, corrected with the integral outside
    q=path(b);r=np.hypot(q[:,0],q[:,1]);a=np.unwrap(np.arctan2(q[:,1],q[:,0]));sw=a[0]-a[-1]
    tail=lambda r1:quad(lambda u:1/np.sqrt(1/b**2-u*u*(1-2*u)),0,1/r1)[0]
    tot=sw+tail(r[0])+tail(r[-1])-np.pi;print(f'b={b}: bends {np.degrees(tot):.2f} deg, exact {np.degrees(defl(b)):.2f}')
print('B3 for 180 deg',brentq(lambda b:defl(b)-np.pi,5.25,6),' B4 for 360 deg',brentq(lambda b:defl(b)-2*np.pi,5.1965,5.3))
print('edge/hole =',np.sqrt(27)/2)
G,c,Ms,AU,ly=6.6743e-11,2.99792458e8,1.98847e30,1.495978707e11,9.4607e15;D=16.8e6*3.0857e16
for M in(6.5e9,6.2e9):
    m=G*M*Ms/c**2;print(M,'hole across',4*m/1e9/1e3,'billion... km e9:',4*m/1e12,'AU',4*m/AU,'edge uas',2*np.sqrt(27)*m/D/(np.pi/180/3600*1e-6))
print('dist Mly',D/ly/1e6,'| 42 uas at the Moon, cm',42e-6/3600*np.pi/180*3.844e8*100,'| lambda/D Earth uas',1.3e-3/1.2742e7/(np.pi/180/3600*1e-6))
# gas tracer: circular-orbit frequency shift, edge-on, compare with textbook g = sqrt(1-3/r)/(1 -/+ r^-1.5 b)
import gas
print('photon-ring angle -> b =',80*np.sin(gas.PSIC)/np.sqrt(1-2/80))
