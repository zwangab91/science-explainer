import numpy as np
kB=1.380649e-23;NA=6.02214076e23;R=kB*NA;T=293.15;eta=1.0016e-3;m=18.015e-3/NA;rho=998.2;n=rho/m
D=lambda a:kB*T/(6*np.pi*eta*a)
a=.5e-6
print('D 1um dia um2/s',D(a)*1e12)
for nm,r in(('speck 1um',.5e-6),('10um',5e-6),('pollen 100um',50e-6),('person r=.3',.3),('person r=.25 (eq vol 65L)',.25)):
    print(nm,'rms/s in mm: 1D %.2e 2D %.2e 3D %.2e'%tuple(np.sqrt(2*d*D(r))*1e3 for d in(1,2,3)),'mean |2D| %.2e'%(np.sqrt(np.pi*D(r))*1e3))
for t in(60,240):print('cloud 2D rms um',t,np.sqrt(4*D(a)*t)*1e6)
v=np.sqrt(8*kB*T/np.pi/m);print('mean speed',v,'flux hits/s on 1um sphere',n*v/4*4*np.pi*a*a)
# momentum per hit
vt=np.sqrt(kB*T/m);pn=2*m*vt*np.sqrt(np.pi/2);print('mean normal impulse',pn,'shift fm',pn/(6*np.pi*eta*a)*1e15,'proton widths(2*.841fm)',pn/(6*np.pi*eta*a)*1e15/1.682)
print('head on mean speed 2mv',2*m*v/(6*np.pi*eta*a)*1e15,'single component avg <|cos|> etc 1D avg component',pn/(6*np.pi*eta*a)*1e15)
# fluctuation consistency: hits N in time tau, each shift d => rms = d*sqrt(N/3)?? compare with D
N=n*v/4*4*np.pi*a*a;d=pn/(6*np.pi*eta*a);print('random-hit estimate rms 1D per s um',d*np.sqrt(N/3)*1e6,'Einstein',np.sqrt(2*D(a))*1e6)
print('3/2kT',1.5*kB*T,'total 3/2RT',1.5*R*T,'ratio',1.5*R*T/6e-21)
mt=4/3*np.pi*a**3*1050;print('stop time s',mt/(6*np.pi*eta*a))
# Perrin
for r in(.52e-6,.53e-6):print('Perrin 30s 1D rms um',np.sqrt(60*D(r))*1e6,'2D',np.sqrt(120*D(r))*1e6)
print('50um/16 squares',50/16)
print('18 g water in ml',18/.9982)
print('one second steps: 30-s 2D',np.sqrt(4*D(.52e-6)*30)*1e6,'1 s',np.sqrt(4*D(.52e-6))*1e6)
print('--- person in a bath')
for M in(60,70,80):
    V=M/985;a_=(3*V/4/np.pi)**(1/3);g=6*np.pi*eta*a_;tau=M/g;tv=a_**2/1.004e-6
    vs=np.sqrt(kB*T/(M*1.5));print(M,'kg a',round(a_,3),'relax h',tau/3600,'viscous h',tv/3600,'v 1D m/s',vs,'v3D',vs*3**.5,'1s move mm: 1D %.1e 3D %.1e'%(vs*1e3,vs*3**.5*1e3),'bare mass 3D %.1e'%(np.sqrt(3*kB*T/M)*1e3),'film formula 1D %.1e'%(np.sqrt(2*D(a_))*1e3))
# exact Langevin MSD at t=1 s (Stokes drag): 2D[t - tau(1-exp(-t/tau))]
    d=kB*T/g;x=1/tau;print('   exact Langevin 1D rms mm %.2e'%(np.sqrt(2*d*(1-tau*(-np.expm1(-x))))*1e3))
for r_ in(5e-6,50e-6):print('radius',r_,'relax s',4/3*np.pi*r_**3*1050/(6*np.pi*eta*r_),'viscous s',r_**2/1.004e-6)
