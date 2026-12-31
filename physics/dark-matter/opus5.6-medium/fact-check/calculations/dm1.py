import sys
import numpy as np
from math import erfc,sqrt,pi
d=np.genfromtxt(sys.argv[1],delimiter=',',skip_header=2);R,V,E,Vg,Vd=d[:,:5].T
kly=3.2616
print('r_kpc V Vbar(.5) V2/Vb2 for M/L .5 .7 1')
for i in (3,8,12,16,20,22,24,26,28,32,36,42):
    f=lambda a:V[i]**2/(a*Vd[i]**2+np.sign(Vg[i])*Vg[i]**2)
    print('%.1f (%.0f kly) %.0f %.0f | %.2f %.2f %.2f'%(R[i],R[i]*kly,V[i],(.5*Vd[i]**2+Vg[i]**2)**.5,f(.5),f(.7),f(1)))
G=6.674e-11;Ms=1.989e30;AU=1.496e11
for n,a in (('Mercury',.387),('Earth',1),('Jupiter',5.203),('Neptune',30.07)): print(n,'%.1f km/s'%((G*Ms/a/AU)**.5/1e3))
print('esc',(2*G*Ms/AU)**.5/1e3,'M from Neptune %.3e'%(5.43e3**2*30.07*AU/G),'with 5.4,4.5e12 %.3e'%(5.4e3**2*4.5e12/G))
Vol=4/3*pi*6.371e6**3
for r in(.3,.4,.55): print('rho',r,'GeV/cc -> kg in Earth %.3f'%(r*1.7827e-27*1e6*Vol))
print('0.5%%=1 in 200; 2.6 sigma one-sided 1 in %.0f'%(1/(.5*erfc(2.6/sqrt(2)))),'Planck',.120/.0224)
print('halo 292 kpc diam Mly',2*292*3.2616/1e3,'231-353:',2*231*3.2616/1e3,2*353*3.2616/1e3)
# main-cluster plasma offset, Clowe table 2
def sep(a,b): return np.hypot((a[0]-b[0])*15*np.cos(np.radians(55.94)),a[1]-b[1])
B1=(35.3,-56.3);P1=(30.2,-35.9);B2=(16.0,-35.1);P2=(21.2,-30.0)
for n,a,b in(('main BCG-plasma',B1,P1),('sub BCG-plasma',B2,P2),('BCG-BCG',B1,B2),('plasma-plasma',P1,P2)): print(n,'%.0f arcsec %.0f kpc'%(sep(a,b),sep(a,b)*4.413))
# simulation: energies in the visible-only run
N=320000;P=np.fromfile(sys.argv[2]+'/ic.bin','f4').reshape(-1,7);NM=20000
rng=np.random.default_rng(0);s=NM+rng.choice(NT:=300000,3000,replace=False)
m=P[:NM,6]*4.30091e-6
X=P[s,:3];U=P[s,3:6];phi=np.zeros(len(s))
for k in range(len(s)): phi[k]=-(m/np.sqrt(((P[:NM,:3]-X[k])**2).sum(1)+.16)).sum()
K=.5*(U**2).sum(1);r=np.hypot(X[:,0],X[:,1])
# scale star part only
st=np.arange(NM)<14000
phs=np.array([-(m[st]/np.sqrt(((P[:NM][st,:3]-x)**2).sum(1)+.16)).sum() for x in X])
for a in(.5,.7,1.):
    p=phi+phs*(a/.5-1);un=(K+p)>0
    print('M/L',a,'unbound share of tracers %.2f'%un.mean(),'by radius',[ (lo,hi,round(float(un[(r>=lo)&(r<hi)].mean()),2)) for lo,hi in((0,3),(3,6),(6,10),(10,15),(15,25),(25,45))])
M=np.memmap(sys.argv[2]+'/gal0.f16','f2','r',shape=(91,320000,3))
for sn in(0,12,25,40):
    q=M[sn,NM:].astype('f4');rr=np.hypot(q[:,0],q[:,1]);i5=r0<5 if sn else None
    if sn==0: r0=rr;print('t0 median r',np.median(rr))
    else: print(sn*8,'Myr median r %.1f; tracers that began <5 kpc: median %.1f, share still <10 kpc %.2f'%(np.median(rr),np.median(rr[r0<5]),(rr[r0<5]<10).mean()))
