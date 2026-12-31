"""Two futures + one collapse. Solves the expansion with a real field equation, then the light cone:
what a telescope in our galaxy sees at time t of a galaxy at comoving distance chi (Gly today)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from phys import *
H=H0
def lcdm(tmax=170,Om=.311):
    t0=age(1,Om,H,one)
    s=solve_ivp(lambda t,y:[y[0]*H*np.sqrt(Om/y[0]**3+Or/y[0]**4+1-Om-Or)],(t0,tmax),[1.],rtol=1e-9,atol=1e-12,dense_output=True)
    t=np.linspace(t0,tmax,20000);return t,s.sol(t)[0]
def field(m2,f,OmL,Om,th_i,h=H,tmax=170):
    """axion-type field, V/(3H0^2Mp^2)= m2 f^2/3 (1-cos th)+OmL ; time in 1/H0. starts at a=.01"""
    V=lambda th:m2*f*f/3*(1-np.cos(th))
    def rhs(x,y):
        a,th,p,H_=y;return [a*H_,p,-3*H_*p-m2*np.sin(th),-1.5*Om/a**3-2*Or/a**4-.5*f*f*p*p]
    a0=.01;h0=np.sqrt(Om/a0**3+Or/a0**4+V(th_i)+OmL)
    ev=lambda x,y:y[0]-.004;ev.terminal=True;ev.direction=-1
    s=solve_ivp(rhs,(2/3/h0,tmax*h),[a0,th_i,0,h0],rtol=1e-8,atol=1e-11,events=ev,max_step=.05,method='DOP853')
    x,a=s.t,s.y[0];rho=f*f*s.y[2]**2/6+V(s.y[1])+OmL;pr=f*f*s.y[2]**2/6-V(s.y[1])-OmL
    return x/h,a,s.y[3],rho,pr/rho
def tune(f,m2,Om,OmL):
    def g(th):
        t,a,Hh,r,w=field(m2,f,OmL,Om,th,tmax=30);i=np.argmax(a>=1) if (a>=1).any() else -1
        return np.interp(1,a[:i+1],Hh[:i+1])-1 if i>0 else -1
    return brentq(g,.3,3.13,xtol=1e-5)
def clean(t,a):
    i=np.argmax(a>=1);t0=np.interp(1,a[:i+1],t[:i+1]);return t,a,t0
if __name__=='__main__':
    th=tune(1.,2.4,.311,0.);t,a,Hh,r,w=field(2.4,1.,0.,.311,th);t,a,t0=clean(t,a);print('fade: th',th,'t0',t0,'w0',np.interp(t0,t,w),'H0 check',np.interp(t0,t,Hh))
    for T in(20,30,50,100,150,163):print(' a',T,np.interp(T,t,a),'DE',np.interp(T,t,r))
    acc=np.gradient(np.gradient(a,t),t);k=(t>t0);print(' stops accelerating at +',t[k][np.argmax(acc[k]<0)]-t0)
    np.savez('fade.npz',t=t,a=a,t0=t0)
    # collapse: benchmark of Luu, Qiu, Tye (2506.24011)
    mH=(2.93e-33/ (67.46*2.1332e-35))**2 # (m/H0)^2, H0 hbar = 2.133e-33 h eV
    t,a,Hh,r,w=field(mH,1.,-1.61,.28,.82*np.pi,h=67.46*KM,tmax=60);t,a,t0=clean(t,a);print('collapse t0',t0,'max a',a.max(),'at +',t[np.argmax(a)]-t0,'end',t[-1],'w0',np.interp(t0,t,w))
    np.savez('coll.npz',t=t,a=a,t0=t0)
    t,a=lcdm();early=np.geomspace(.01,1,4000);te=np.array([age(q,.311,H,one) for q in early[::10]]);np.savez('const.npz',t=np.r_[te[:-1],t],a=np.r_[early[::10][:-1],a],t0=t[0]);print('const a(150+t0)',np.interp(t[0]+150,t,a))
