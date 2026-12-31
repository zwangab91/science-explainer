"""Horizon numbers from first principles (flat LCDM, Planck 2018)."""
import numpy as np, camb, json
from scipy.integrate import quad
p=camb.set_params(H0=67.36,ombh2=.02237,omch2=.1200,tau=.0544,mnu=.06,ns=.9649,As=2.1e-9)
r=camb.get_background(p); d=r.get_derived_params(); zs=d['zstar']; MPC=3.2615638e6 # ly
eta0=r.conformal_time(0); es=r.conformal_time(zs); D=eta0-es
print('z*',zs,'eta0',eta0,'eta*',es,'Mpc; comoving dist',D, D*MPC/1e9,'Gly')
print('age at z*',r.physical_time(zs)*1e9,'yr')
print('separation of opposite spots then',2*D/(1+zs)*MPC/1e6,'Mly; light reach',es/(1+zs)*MPC/1e6,'Mly ratio',2*D/es)
th=np.degrees(es/D);print('reach angle deg',th,'patch diameter',2*th,'patches',4*np.pi/(2*np.pi*(1-np.cos(np.radians(th)))))
# early radiation era with real g*: t(a), eta(a)
# at t=1 s
def T_of_t(t,g=10.6): # MeV; t=2.42/sqrt(g) T^-2
    return np.sqrt(2.42/np.sqrt(g)/t)
T1=T_of_t(1.0);T0=2.7255*8.617e-11 # MeV
# photon T vs a: entropy g*s
a1=(3.909/10.6)**(1/3)*T0/T1
print('t=1s: T',T1,'MeV a',a1,'separation ly',2*D*MPC*a1,'light reach ls',2.0)
for tt in (60.,1e5,3.15e7*1e3):
    g=3.36 if tt>1000 else 6; T=T_of_t(tt,g);a=(3.909/(3.909 if tt>1000 else 7))**(1/3)*T0/T
    print(tt,'s sep ly',2*D*MPC*a,'reach ly',2*tt/3.156e7)
# end of inflation, T=1e15 GeV instantaneous reheating
T=1e15;g=106.75;a=(3.909/g)**(1/3)*T0/1e3/T;obs=2*eta0*3.0857e22;size=a*obs
H=np.sqrt(np.pi**2*g/90)*T**2/2.435e18;Hinv=1.9733e-16/H
print('a_end',a,'observable universe diameter then',size*100,'cm');print('1/H =',Hinv,'m; efolds needed ln(D/Hinv)',np.log(size/Hinv),'doublings',np.log2(size/Hinv))
print('2^90',2.**90,'start size with 90 doublings',size/2**90,'m; vs proton 1.68e-15',1.68e-15/(size/2**90),'duration',90*np.log(2)/H*6.582e-25,'s')
for T in (1e13,1e14,1e15,6e15):
    a=(3.909/g)**(1/3)*T0/1e3/T;H=np.sqrt(np.pi**2*g/90)*T**2/2.435e18;print(T,'size cm',a*obs*100,'doublings',np.log2(a*obs/(1.9733e-16/H)),'dur of 90 doublings',90*np.log(2)/H*6.58e-25)
# table for on-screen clock: t(s), separation(ly), reach(ly)
tab=[]
for lz in np.linspace(np.log10(1+zs),9.0,60):
    z=10**lz-1;tab.append((r.physical_time(z)*3.156e16,2*D*MPC/(1+z),r.conformal_time(z)*MPC/(1+z)))
json.dump(tab,open('tab.json','w'))
print(tab[0],tab[-1])
print('tea: 333K * 4.1e-5 rms =',333*4.1e-5)
# independent check: plain Friedmann integrals, no cosmology code
h=.6736;Om=.1424/h**2+.06/93.14/h**2*0;Or=4.18e-5/h**2;c0=2997.92458/h
E_=lambda z:np.sqrt(Or*(1+z)**4+Om*(1+z)**3+1-Om-Or)
Dc=c0*quad(lambda z:1/E_(z),0,zs,limit=400)[0];e2=c0*quad(lambda a:1/np.sqrt(Or+Om*a+(1-Om-Or)*a**4),0,1/(1+zs))[0]
print('CHECK by hand: distance',Dc,'Mpc, reach',e2,'Mpc, angle',np.degrees(e2/Dc),'deg, apart',2*Dc/(1+zs)*MPC/1e6,'Mly, reach then',e2/(1+zs)*MPC/1e6,'Mly')
# heat spread if a spot and its opposite share a common neighbour: twice the reach, still 50 times too short
print('CMB rms 110 uK / 2.7255 K =',110e-6/2.7255,'; full colour range +-300 uK at contrast 1:',300e-6/2.7255)
