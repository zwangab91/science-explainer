"""Independent physics for the neutron star film. Two independent integrations of light paths."""
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
G=6.6743e-11;c=2.99792458e8;Ms=1.98847e30
def psi_out(R,rs,al):
    """swept angle to infinity for a ray leaving radius R at local angle al (<=90deg) from vertical: quadrature"""
    b=R/np.sqrt(1-rs/R)*np.sin(al)
    # u=1/r, u from 0..1/R ; substitute u=(1-x^2)/R to remove endpoint singularity
    def f(x):
        u=(1-x*x)/R;q=1/b**2-u*u+rs*u**3
        return 2*x/R/np.sqrt(max(q,1e-300))
    return quad(f,0 if al<np.pi/2-1e-9 else 1e-7,1,limit=400,epsabs=1e-11)[0]
def psi_ode(R,rs,al):
    """same, by integrating the full null geodesic in t,r,phi with Christoffel symbols, affine parameter"""
    f=1-rs/R
    y0=[R,0,np.sqrt(f)*np.cos(al),np.sin(al)/R]; # local energy 1
    ut=1/np.sqrt(f)
    def rhs(l,y):
        r,ph,pr,pp=y;F=1-rs/r;pt=ut*f/F   # E=f*ut conserved
        return [pr,pp,-.5*F*rs/r**2*pt**2+.5*rs/r**2/F*pr**2+F*r*pp**2,-2/r*pr*pp]
    s=solve_ivp(rhs,(0,1e9*R),y0,rtol=1e-11,atol=1e-13,method='DOP853')
    r,ph,pr,pp=s.y[:,-1];return ph+ r*pp/pr   # remaining sweep ~ b/r
if __name__=='__main__':
    for M,Rk in [(1.4,12.),(1.4,11.4),(1.4,13.),(2.08,12.5)]:
        rs=2*G*M*Ms/c**2;R=Rk*1e3;u=rs/R;f=np.sqrt(1-u);g=G*M*Ms/R**2/f
        pm=psi_out(R,rs,np.pi/2);po=psi_ode(R,rs,np.pi/2)
        print(f'M={M} R={Rk}km rs={rs/1e3:.3f}km u={u:.4f} g={g:.3e} ({g/9.80665:.3e} g) blueshift={1/f:.4f} psi_max={np.degrees(pm):.3f} / {np.degrees(po):.3f} deg sky frac={(1-np.cos(pm))/2:.4f} density={M*Ms/(4/3*np.pi*R**3):.3e}')
        if Rk==12:
            Re=R*f/(1-1.5*u);h=1.7
            print(' effective ground radius',Re,'horizon dist @1.7m bent',np.sqrt(2*Re*h),'straight',np.sqrt(2*R*h))
            print(' fall 1 m: t(us)',np.sqrt(2/g)*1e6,'v km/s',np.sqrt(2*g)/1e3,' coin 2.5 g energy J',.0025*g,'t TNT',.0025*g/4.184e9)
            print(' 70kg weight in tonnes-force',70*g/9.80665/1e3,'great pyramids(5.9Mt)',70*g/9.80665/5.9e9)
            print(' teaspoon 5ml mean density, tonnes',5e-6*M*Ms/(4/3*np.pi*R**3)/1e3)
            for T in(2e5,1e6): print(' H atmosphere scale height mm at',T,2*1.38e-23*T/(1.67e-27*g)*1e3)
            for psi in (90,):
                al=brentq(lambda a:psi_out(R,rs,a)-np.radians(psi),.1,1.57);print(' star on true horizon (psi=90) appears at altitude',90-np.degrees(al))
            print(' overhead shrink dal/dpsi',.01/psi_out(R,rs,.01))
            print(' spin 75.886 s -> own watch',75.886*f,' equator speed km/s',2*np.pi*R/75.886/1e3,' surface gap clock: 10y ->',10/f)
            print(' visible surface from far',(1-np.cos(pm))/2, 'photon sphere km',1.5*rs/1e3)
            # local ground sag check: full geodesic vs parabola
            import math
            s=260.;f1=1-u
            rhs=lambda phi,y:[y[1],-y[0]+1.5*rs*y[0]**2]
            so=solve_ivp(rhs,(0,s/R),[1/R,0],rtol=1e-13,atol=1e-22);print(' ray rise over 260 m: exact',(1/so.y[0,-1]-R)/f,'model',s*s/2/Re)
    # squeezed star: opening half angle of sky for R<1.5rs
    rs=2*G*1.4*Ms/c**2
    for x in (2.9,2,1.5,1.3,1.15,1.05,1.01):
        R=x*rs
        if x>=1.5: a=90
        else: a=np.degrees(np.arcsin(1.5*np.sqrt(3)*rs*np.sqrt(1-1/x)/R))
        print('R/rs',x,'R km',R/1e3,'sky half-angle',round(a,2),'blueshift',1/np.sqrt(1-1/x))
