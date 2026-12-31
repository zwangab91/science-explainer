import numpy as np
# fraction of swerves shown and positions; Moller check from trace algebra in the massless limit
def me(th):
    s=1.;t=-(1-np.cos(th))/2;u=-(1+np.cos(th))/2
    return 2*((s*s+u*u)/t**2+2*s*s/(t*u)+(s*s+t*t)/u**2)   # |M|^2/e^4 averaged
for d in(24,40,60,90): 
    th=np.radians(d); f=(3+np.cos(th)**2)**2/np.sin(th)**4; print(d,me(th)/f)  # must be constant
c=np.cos(np.radians(24)); print('excluded cone 24 deg; solid angle kept',c)
print('sq side ratio',1/np.sqrt(137.036), 520/137.036)
print('dist share of answer: 1->2nd term',.0011614,.0000017723/.0011614)
