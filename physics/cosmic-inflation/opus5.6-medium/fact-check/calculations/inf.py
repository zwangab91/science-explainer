# Cosmic Inflation: every number in the film, from first principles (own integrals, no cosmology package).
# Inputs: Planck 2018 H0=67.36, omega_b h2=0.02237, omega_c h2=0.1200, one 0.06 eV neutrino, T0=2.7255 K, last scattering z=1089.9
import numpy as np
from math import pi,log,log2,log10,sqrt,degrees,cos,radians
from scipy.integrate import quad
Mpc=3.0857e22;ly=9.4607e15;c=2.99792e8;yr=3.15576e7;h=.6736;H0=h*1e5/Mpc
og=2.4728e-5/h**2;nu1=7/8*(4/11)**(4/3)*3.046/3*og;om=(.02237+.1200)/h**2;T0=2.7255;kT0=T0*8.6173e-5
def nm(a):                      # one massive neutrino, energy density relative to massless
    y=.06/(1.9525*8.6173e-5)*a; f=lambda x:x*x*sqrt(x*x+y*y)/(np.exp(x)+1)
    return quad(f,0,40)[0]/5.6822
ga=np.logspace(-10,0,161);gn=np.array([nm(a) for a in ga])
def E(a):n=np.interp(log(a),np.log(ga),gn);r=og+nu1*(2+n);return sqrt(r/a**4+om/a**3+1-om-og-nu1*(2+gn[-1]))
eta=lambda a1,a2:quad(lambda x:1/(np.exp(x)*E(np.exp(x))),log(a1),log(a2),limit=300)[0]*c/H0/Mpc
age=lambda a:quad(lambda x:1/E(np.exp(x)),log(1e-10),log(a),limit=300)[0]/H0/yr
zs=1089.9;a=1/(1+zs);D=eta(a,1);r=eta(1e-10,a)
print('age at last scattering %.0f yr; distance %.0f Mpc; reach %.1f Mpc'%(age(a),D,r))
print('opposite spots %.1f million ly apart; light reach %.3f million ly; ratio %.0f'%(2*D*a*Mpc/ly/1e6,r*a*Mpc/ly/1e6,2*D/r))
th=degrees(r/D);print('reach %.2f deg; patch %.2f deg across; patches on the sky %.0f'%(th,2*th,2/(1-cos(radians(th)))))
for lab,t in(('290,000 yr',2.9e5),('3,000 yr',3e3),('2,500 yr',2.5e3)):
    lo,hi=1e-9,1e-2
    for _ in range(60):
        m=sqrt(lo*hi); lo,hi=(m,hi) if age(m)<t else (lo,m)
    print(lab,'separation %.3g ly, reach %.3g ly'%(2*D*lo*Mpc/ly,eta(1e-10,lo)*lo*Mpc/ly))
# one second: radiation with photons, e+-, 3 neutrinos (g=10.6 at about 0.9 MeV), entropy carried to today
hbar=6.5821e-22;mp=2.4353e21 # MeV s, MeV
def gstar(T): # exact e+- mass effect
    x=.511/T;i=quad(lambda p:p*p*sqrt(p*p+x*x)/(np.exp(sqrt(p*p+x*x))+1),0,40)[0];return 2+7/8*6+4*i/(2*pi**2)*30/pi**2
T=1.
for _ in range(50):T=sqrt(sqrt(90/(pi**2*gstar(T)))*mp*hbar/(2*1.))
s=2+4*quad(lambda p:p*p*(sqrt(p*p+(.511/T)**2)+p*p/3/sqrt(p*p+(.511/T)**2))/(np.exp(sqrt(p*p+(.511/T)**2))+1),0,40)[0]/(2*pi**2)*45/(2*pi**2)
a1=(2/s)**(1/3)*kT0/1e6/T
print('1 s: T %.3f MeV, g %.2f, separation %.1f ly, light reach 2.0 light-seconds'%(T,gstar(T),2*D*a1*Mpc/ly))
# inflation ending in a hot soup at temperature T_R (g=106.75), entropy conserved afterwards
print('\nT_R GeV | size of everything we see | least doublings | 90 doublings take')
R=(eta(1e-10,1))*2*Mpc
for TR in(1e3,1e9,1e13,1e15,5.9e15):
    ae=(43/11/106.75)**(1/3)*kT0/1e9/TR;H=sqrt(pi**2*106.75/90)*TR**2/2.4353e18;hl=1.97327e-16/H;L=R*ae
    print('%.1e | %.3g m | %.1f | %.1e s'%(TR,L,log2(L/hl),90*log(2)*6.5821e-25/H))
    if TR==1e15:
        st=L/2**90;print('   start %.2g m = proton (1.68e-15 m) / %.2g; light reach %.2g m; start/reach %.2f; after 90 doublings %.2g times the reach'%(st,1.68e-15/st,hl,st/hl,L/hl))
print('2^31 %.2g, 2^42 %.2g, 2^73 %.2g, 2^90 %.3g'%(2.**31,2.**42,2.**73,2.**90))
V=(3*pi**2*2.1e-9/2*.036)**.25*2.4353e18;print('r<0.036 gives inflation energy below %.2g GeV, so T_R below %.2g GeV'%(V,V*(30/pi**2/106.75)**.25))
print("Guth's 65 time constants = %.0f doublings; 60 = %.0f"%(65/log(2),60/log(2)))
print('tea at 60 C: rms %.3f C; colour range 300 uK / T0 = 1/%.0f'%(333.15*110e-6/T0,T0/300e-6))
print('strength of ripples over a factor 1000 in size, n_s 0.9649: %.0f%% change in height'%(100*(1000**(.0351/2)-1)))
