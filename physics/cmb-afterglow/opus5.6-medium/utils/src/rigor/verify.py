import numpy as np,camb,json
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
h,c,k=6.62607015e-34,2.99792458e8,1.380649e-23;T0=2.7255;me=9.1093837e-31;sT=6.6524587e-29;G=6.6743e-11;Mpc=3.0856775814913673e22;Gyr=3.15576e16;ly=9.4607e15
p=camb.set_params(H0=67.36,ombh2=.02237,omch2=.1200,mnu=.06,omk=0,tau=.0544,As=2.1e-9,ns=.9649,lmax=2600);r=camb.get_results(p);d=r.get_derived_params()
print('CAMB: age %.3f Gyr zstar %.1f rstar %.1f Mpc'%(d['age'],d['zstar'],d['rstar']))
zs=d['zstar'];ts=r.physical_time(zs);print('t(z*) = %.0f yr'%(ts*1e9),' T(z*) = %.0f K'%(T0*(1+zs)),'stretch',1+zs)
print('comoving distance to last scattering %.1f Gly; it was then %.1f Mly away'%(r.comoving_radial_distance(zs)*Mpc/ly/1e9,r.comoving_radial_distance(zs)*Mpc/ly/1e6/(1+zs)))
# own Peebles recombination
H0=67.36e3/Mpc;Om=.3153;Or=4.15e-5/.6736**2;H=lambda z:H0*np.sqrt(Or*(1+z)**4+Om*(1+z)**3+1-Om-Or)
Yp=.245;nb=.02237*1.8784e-26/1.6735e-27;nH0=nb*(1-Yp);E=13.605693*1.602176634e-19;hb=h/2/np.pi
def saha(z):
    T=T0*(1+z);S=(2*np.pi*me*k*T/h**2)**1.5*np.exp(-E/k/T)/(nH0*(1+z)**3);return (-S+np.sqrt(S*S+4*S))/2 if S<1e8 else 1.
def rhs(z,x):
    x=x[0];T=T0*(1+z);n=nH0*(1+z)**3;t4=T/1e4;a=1.14*4.309e-19*t4**-.6166/(1+.6703*t4**.53)
    b=a*(2*np.pi*me*k*T/h**2)**1.5*np.exp(-E/4/k/T);lam=121.5682e-9;K=lam**3/(8*np.pi*H(z));L=8.2246;n1=(1-x)*n
    C=(1+K*L*n1)/(1+K*(L+b)*n1);return [C*(a*x*x*n-b*(1-x)*np.exp(-3*E/4/k/T))/(H(z)*(1+z))]
z0=brentq(lambda z:saha(z)-.99,1300,1900);s=solve_ivp(rhs,[z0,200],[.99],method='LSODA',rtol=1e-8,dense_output=True)
xe=lambda z:np.where(z>z0,1.,s.sol(np.clip(z,200,z0))[0])
zz=np.linspace(200,1800,4000);tau=np.concatenate([[0],np.cumsum((lambda f:(f[1:]+f[:-1])/2*np.diff(zz))(xe(zz)*nH0*(1+zz)**2*sT*c/np.array([H(z) for z in zz])))])
print('own Peebles model: z(xe=.5)=%.0f, z(tau=1)=%.0f'%(brentq(lambda z:xe(z)-.5,900,1600),np.interp(1,tau,zz)))
g=np.exp(-tau)*np.gradient(tau,zz);print('visibility peak z=%.0f'%zz[g.argmax()]);lo,hi=[np.interp(q,1-np.exp(-tau),zz) for q in(.16,.84)];print('68%% of photons last scattered between z %.0f and %.0f = %.0f-%.0f kyr'%(lo,hi,r.physical_time(hi)*1e6,r.physical_time(lo)*1e6))
for z in(1500,1200,1090,1000,800):print('z',z,'t %.0f kyr T %.0f K xe %.3g mean free path %.3g ly'%(r.physical_time(z)*1e6,T0*(1+z),xe(z),1/(xe(z)*nH0*(1+z)**3*sT)/ly))
json.dump(dict(z=zz.tolist()[::20],xe=xe(zz).tolist()[::20],tau=tau.tolist()[::20],t=[r.physical_time(z)*1e6 for z in zz[::20]]),open('rigor/recomb.json','w'))
n=16*np.pi*1.2020569*(k*T0/h/c)**3;print('photons per cm3 %.1f ; hits on 1 cm2 (all sky one side) %.2e /s'%(n/1e6,n*c/4/1e4))
B=lambda nu,T:2*nu**2/c**2/np.expm1(h*nu/k/T)
tot=quad(lambda v:B(v,T0),1e8,3e12,points=[1e11,5e11])[0]
for f in(10e9,30e9,50e9):print('fraction of photons below %.0f GHz: %.4f'%(f/1e9,quad(lambda v:B(v,T0),1e6,f)[0]/tot),' on a 150 cm2 palm: %.1e /s'%(quad(lambda v:B(v,T0),1e6,f)[0]*np.pi*150e-4))
print('peak wavelength then %.2f um, now %.2f mm; 7.35 cm was then %.0f um'%(2897.77/(T0*(1+zs)),2.89777/T0,73500/(1+zs)))
d_=np.loadtxt('rigor/firas.txt');nu=d_[:,0]*100*c;I=2*h*nu**3/c**2/np.expm1(h*nu/k/2.725)*1e20;print('FIRAS vs Planck 2.725K max diff %.2g%% of peak; max error bar /peak (first 34) %.2g'%(100*abs(I-d_[:,1]).max()/I.max(),d_[:34,2].max()/1e3/I.max()))
print('photo at',ts/d['age']*80*365.25*24,'hours in an 80-year life')
# colour & brightness of a blackbody (CIE 1931 Wyman fits)
def g1(x,m,a,b):return np.exp(-.5*((x-m)*np.where(x<m,a,b))**2)
w=np.arange(380,781,2.);X=1.056*g1(w,599.8,.0264,.0323)+.362*g1(w,442,.0624,.0374)-.065*g1(w,501.1,.049,.0382);Y=.821*g1(w,568.8,.0213,.0247)+.286*g1(w,530.9,.0613,.0322);Z=1.217*g1(w,437,.0845,.0278)+.681*g1(w,459,.0385,.0725)
def col(T):
    L=2*h*c**2/(w*1e-9)**5/np.expm1(h*c/(w*1e-9)/k/T)*2e-9;xyz=np.array([(L*q).sum() for q in(X,Y,Z)]);M=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]]);return 683*xyz[1],M@xyz/(xyz[1]+1e-300)
tab=[]
for T in(6000,4500,3500,2970,2500,2000,1500,1200,1000,800,700,600):
    L,q=col(T);z=T/T0-1;print('T %d z %.0f t %.3g Myr luminance %.3g cd/m2 rgb/Y'%(T,z,r.physical_time(z)*1e3,L),q.round(2));tab.append([T,L]+q.tolist())
json.dump(tab,open('rigor/bb.json','w'))
ts_=[ts,.01,.1,1,3,6,9,12,d['age'],20]
print('comoving radius seen at age t:',[(round(t,4),round((r.conformal_time(0)-0)*0+ (r.conformal_time(r.redshift_at_comoving_radial_distance(0)) if 0 else 0),1)) for t in ts_][:0])
et=lambda z:r.conformal_time(z)*Mpc/ly/1e9
for z in(10,3,1,.5,0):print('z',z,'age %.2f Gyr: afterglow shell comoving radius %.2f Gly'%(r.physical_time(z),et(z)-et(zs)))
