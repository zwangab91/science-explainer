import numpy as np
from scipy.integrate import quad
from math import erfc,sinh,sqrt
KM=1/977.792;H0=67.4*KM;c=.306601 # Mpc/yr*1e-6 -> Mpc/Gyr=306.601
C=306.601
def E(a,Om,w0,wa,Or=9.1e-5):return np.sqrt(Om/a**3+Or/a**4+(1-Om-Or)*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a)))
def look(a,Om,w0,wa,h=H0):return quad(lambda x:1/(x*h*E(x,Om,w0,wa)),a,1)[0]
def age(a,*p):return quad(lambda x:1/(x*H0*E(x,*p)),1e-8,a,limit=300)[0]
def dc(z,*p):return quad(lambda x:C/(x*x*H0*E(x,*p)),1/(1+z),1)[0]
L=(.311,-1,0)
for z in(.295,.51,.706,.934,1.321,1.484,2.33):print(z,'lookback %.2f'%look(1/(1+z),*L),'dc %.0f Mpc'%dc(z,*L))
def q(a,Om,w0,wa):
    de=(1-Om)*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a));return Om/a**3+de*(1+3*(w0+wa*(1-a)))
from scipy.optimize import brentq
for n,p in(('LCDM',L),('w0wa mean',(.311,-.82,-.63)),('w0wa MAP',(.312,-.78,-.75))):
    a=brentq(lambda a:q(a,*p),.3,.9);print(n,'accel z %.2f lookback %.2f age %.2f t0 %.2f'%(1/a-1,look(a,*p),age(a,*p),age(1,*p)))
for n,(w0,wa) in dict(mean=(-.82,-.63),MAP=(-.78,-.75),desi_pp=(-.838,-.62),desi_des5=(-.752,-.86)).items():
    X=lambda a:a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a));ap=1+(1+w0)/wa;p=(.311,w0,wa)
    pushp=-(1+3*(w0+wa*(1-ap)))*X(ap);aa=np.linspace(.4,1,2000);pu=-(1+3*(w0+wa*(1-aa)))*X(aa);
    print(n,'peak lookback %.2f X %.3f drop %.1f%%'%(look(ap,*p),X(ap),100*(1-1/X(ap))),'push now/at peak-density %.2f, max push %.2f at %.1f, X(8Gyr) %.3f'%(pu[-1]/pushp,pu.max(),look(aa[pu.argmax()],*p),X(brentq(lambda a:look(a,*p)-7.95,.4,.9))),'q0 %.2f'%(.5*q(1,*p)))
for s in(3,3.2,3.4,4.2,5):print(s,'1 in %.0f'%(1/erfc(s/2**.5)),'one-sided 1 in %.0f'%(2/erfc(s/2**.5)))
G=6.6743e-11;h=67.4e3/3.0857e22;rl=3*h*h/(8*np.pi*G)*.689;m=rl*4/3*np.pi*6.371e6**3
print('rho %.2e, Earth-size ball %.2f mg'%(rl,m*1e6),{d:round(m/(2650*np.pi/6*(d*1e-3)**3),1) for d in(.25,.5,1)})
print('147.1 Mpc = %.0f Mly'%(147.1*3.26156))
def D(Om,Ol,z):
    k=1-Om-Ol;v=quad(lambda x:1/np.sqrt(Om*(1+x)**3+k*(1+x)**2+Ol),0,z)[0];return v if abs(k)<1e-9 else sinh(sqrt(k)*v)/sqrt(k)
print('flux vs open .3: %.2f, open .2: %.2f, EdS %.2f'%tuple((D(a,0,.5)/D(.311,.689,.5))**2 for a in(.3,.2,1)),'dist ratio .2: %.3f'%(D(.311,.689,.5)/D(.2,0,.5)))
HL=H0*np.sqrt(.689);
from scipy.integrate import solve_ivp
s=solve_ivp(lambda t,y:[y[0]*H0*E(y[0],*L)],(0,150),[1.],rtol=1e-9);print('a at +150 Gyr %.0f'%s.y[0][-1]);s=solve_ivp(lambda t,y:[y[0]*H0*E(y[0],*L)],(0,50),[1.],rtol=1e-9);print('a at +50 %.1f'%s.y[0][-1])
