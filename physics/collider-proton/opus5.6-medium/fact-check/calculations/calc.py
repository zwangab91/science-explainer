import numpy as np
c=299792458.;g=6800/0.93827209;b=np.sqrt(1-1/g**2)
print('gamma',g,'lag m',c/(2*g*g),'moon frac',c/3.844e8,'lap',26659/g,'hoop dia',26659/g/np.pi,'10h',36000/g)
G=2*g*g-1;print('Gamma rel %.3e'%G,'Earth cm',12742e5/G)
for T in(5,12,20):print(T,'ahead',2*g*T,2*g*T/5772,'beside',g*T/5772)
print('crossings',1.6e11/60,'higgs',58.2e-12/78.1e-3,1/(58.2e-12/78.1e-3),'59.9/80:',80e-3/59.9e-12)
print('crossings in 10 h at 2 big IPs',11245*36000*2)
# visible light of dot vs sun (550 nm)
x=lambda T:14388/(.55*T)
B=lambda T:1/np.expm1(x(T))
th=np.linspace(0,.01,2000001)
for T in(5,20):
    Tp=2*g*T/(1+(g*th)**2);f=np.where(Tp>150,B(np.maximum(Tp,150)),0)*2*np.pi*th
    print(T,'dot/sunlight',np.sum((f[1:]+f[:-1])/2)*(th[1]-th[0])/(B(5772)*6.8e-5))
# Terrell: numeric light-travel-time silhouette of sphere, beta .95, far observer perpendicular
be=.95;Gm=1/np.sqrt(1-be*be);u=np.random.default_rng(1).normal(size=(400000,3));u/=np.linalg.norm(u,axis=1)[:,None]
xs=u[:,0]/Gm-be*(-u[:,2])*-1 # z toward observer; light from z leaves earlier by -z => x shift = +be*z
print('apparent half width',np.abs(xs).max())
# head-on distance: sight line to wall in arcs
print('straight-ahead wall distance m',np.sqrt(2*2804*.0232))
