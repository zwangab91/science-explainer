import numpy as np
from scipy.special import ellipk
def ex(t):
    K=np.log(1+2**.5)/2/t;k=2*np.sinh(2*K)/np.cosh(2*K)**2;kp=2*np.tanh(2*K)**2-1;u=-1/np.tanh(2*K)*(1+2/np.pi*kp*ellipk(min(k*k,1-1e-15)));m=(1-np.sinh(2*K)**-4)**.125 if t<1 else 0
    return u,m
for t in(1.01,1.,.99):print(t,ex(t))
