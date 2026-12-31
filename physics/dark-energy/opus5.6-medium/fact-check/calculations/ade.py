import numpy as np
from scipy.integrate import solve_ivp
# Luu, Qiu, Tye 2025 best fit, own integration in units of H0
def run(Om,OL,m2,w0,b=1.,tmax=6):
    V0=.5*(1-Om)*(1-w0)-OL; th=np.arccos(1-V0*3/(b*b*m2)); dth=-np.sqrt(3*(1-Om)*(1+w0))/b
    def f(t,y):
        a,v,x,d=y
        H=v/a;rk=b*b*d*d/6;V=b*b*m2/3*(1-np.cos(x))
        return[v,a*(-.5*Om/a**3-2*rk+V+OL),d,-3*H*d-m2*np.sin(x)]
    e=lambda t,y:y[0]-.01
    e.terminal=True
    s=solve_ivp(f,(0,tmax),[1,1,th,dth],rtol=1e-9,atol=1e-10,events=e,dense_output=True)
    return s
T=977.792/67.46
s=run(.28,-1.61,(2.93e-33/(67.46/3.0857e19*6.582e-16))**2,-.738)
i=s.y[0].argmax();print('aDE: amax %.2f at %.1f Gyr, crunch %.1f Gyr from now, total %.1f'%(s.y[0][i],s.t[i]*T,s.t[-1]*T,s.t[-1]*T+.952*T))
