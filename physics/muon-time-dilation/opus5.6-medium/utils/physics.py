"""Independent check of every number in the film. SI unless noted."""
import numpy as np
c=299792458.;tau=2.1969811e-6;m=105.6583755;me=.51099895
print('mean path at c, no dilation: %.0f m'%(c*tau))
print('15 km: %.1f us = %.1f lifetimes, survival %.1e'%(15e3/c*1e6,15e3/c/tau,np.exp(-15e3/c/tau)))
print('half-life %.3f us'%(tau*np.log(2)*1e6))
H=1907.;v=.9952*c;T=H/v;g0=1/np.sqrt(1-.9952**2)
print('flight %.2f us = %.2f half-lives; gamma at top %.2f; sideways light speed %.4f c'%(T*1e6,T/tau/np.log(2),g0,1/g0))
for v_ in(.9950,.9954,.9881,.9897):print('  v=%.4f gamma=%.2f'%(v_,1/np.sqrt(1-v_**2)))
print('no-dilation survivors of 563: %.1f'%(563*np.exp(-T/tau)),' background-corrected: %.1f'%((563-13)*np.exp(-T/tau)+11))
# Bethe energy loss in dry air + US standard atmosphere
def bethe(g):
    bg2=g*g-1;b2=bg2/g**2;K=.307075;I=85.7e-6;ZA=.49919
    Wm=2*me*bg2/(1+2*g*me/m+(me/m)**2);x=np.log10(np.sqrt(bg2))
    C,a,k,x0,x1=10.5961,.10914,3.3994,1.7418,4.2759
    d=0 if x<x0 else 2*np.log(10)*x-C+a*(x1-x)**k*(x<x1)
    return K*ZA/b2*(.5*np.log(2*me*bg2*Wm/I**2)-b2-d/2)
rho=lambda h:1.225*(1-2.25577e-5*h)**4.2559 # kg/m3
def fall(g,h0,h1=0,n=20000):
    dh=(h0-h1)/n;h=h0;t=p=0
    while h>h1:
        b=np.sqrt(1-1/g**2);dt=dh/(b*c);t+=dt;p+=dt/g
        g-=bethe(g)*rho(h)*.1*dh/m;h-=dh   # kg/m2 -> g/cm2 = .1
        if g<=1.05:return None
    return t,p,g
t,p,g1=fall(g0,H);S=np.exp(-p/tau)
print('SR prediction with energy loss: gamma %.1f -> %.1f, lab %.2f us, muon clock %.3f us, mean factor %.2f, survival %.3f'%(g0,g1,t*1e6,p*1e6,t/p,S))
R=(408-11)/(563-13);dR=R*np.hypot(np.hypot(9,2)/397,np.hypot(10,2)/550)
print('measured survival %.3f +- %.3f -> muon clock %.3f us, factor %.1f (+%.1f -%.1f)'%(R,dR,-tau*np.log(R)*1e6,-T/tau/np.log(R),-T/tau/np.log(R+dR)+T/tau/np.log(R),-T/tau/np.log(R)+T/tau/np.log(R-dR)))
print('mountain height in muon frame: measured factor %.0f m, computed %.0f m; crossing at v: %.2f us'%(H*-tau*np.log(R)/T,H*p/t,p*1e6))
g=6000/m;r=fall(g,15e3)
print('6 GeV from 15 km: arrives %.1f GeV, survival %.2f, factor %.0f'%(r[2]*m/1e3,np.exp(-r[1]/tau),r[0]/r[1]))
print('hand 100-150 cm2 at 1/cm2/min: %.1f-%.1f per s'%(100/60,150/60))
