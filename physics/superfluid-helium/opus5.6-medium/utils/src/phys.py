import numpy as np
from scipy.integrate import solve_ivp
q=7.5e-5*1e-4 # m2/s film volume flow per metre rim (Daunt & Mendelssohn 1939)
d=30e-9;g=9.81
print('film speed m/s',q/d)
for r in(.5e-2,1e-2): print('r',r,'level fall cm/h',2*q/r*3600*100, 'hours for 2.7cm',.027/(2*q/r)/3600)
r=.5e-2;Q=q*2*np.pi*r;print('Q mm3/s',Q*1e9)
for n,rho,mu in(('water 20C',998,1.0e-3),('water 0C',1000,1.79e-3),('He I 2.2K',146,2.6e-6)):
    v=rho*g*d*d/(3*mu);qq=v*d;print(n,'mean v m/s',v,'um/day',v*86400e6,'years to empty',.027/(2*qq/r)/3.156e7)
sig=3.3e-4;rho=145;lc=np.sqrt(sig/rho/g);print('cap length mm',lc*1e3)
# pendant drop family below a flat plate, wetting (contact angle 0): find max volume
def prof(b): # b = curvature at tip (1/lc units) ; s arc
    f=lambda s,y:[np.cos(y[2]),np.sin(y[2]),2*b-y[1]-(np.sin(y[2])/y[0] if y[0]>1e-6 else b),np.pi*y[0]**2*np.sin(y[2])]
    return solve_ivp(f,(0,9),[1e-9,0,0,0],max_step=.02,rtol=1e-8)
for b in(.6,.8,1.,1.2,1.4,1.6,2.):
    s=prof(b);ph=s.y[2];i=np.where((ph[1:]<=0)&(ph[:-1]>0))[0];
    if len(i): j=i[0];print(b,'r',s.y[0][j]*lc*1e3,'h',s.y[1][j]*lc*1e3,'V mm3',s.y[3][j]*(lc*1e3)**3,'neck',ph.max())
Vd=18.9*(lc*1e3)**3;print('drop V',Vd,'R mm',(Vd*.75/np.pi)**(1/3),'every s',Vd/(Q*1e9))
kap=6.62607e-34/(4.0026*1.66054e-27);print('kappa',kap)
print('van der Waals film 30nm = atoms',30/.36, 30/.3)
