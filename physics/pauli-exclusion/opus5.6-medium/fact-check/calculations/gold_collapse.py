import numpy as np
from scipy.optimize import minimize_scalar
c=137.035999; Z=79; N=79
def J(zp,g):
    r=np.linspace(1e-9,30/zp,200001)[1:]; p=r**(2*g)*np.exp(-2*zp*r); p/=np.trapezoid(p,r)
    Q=np.cumsum(p)*(r[1]-r[0]); return 2*np.trapezoid(p*Q/r,r)
def E(zp):
    g=np.sqrt(1-(zp/c)**2)
    return N*(c*c*(g-1)-(Z-zp)*zp/g)+N*(N-1)/2*J(zp,g)
def Enr(zp): return N*(zp*zp/2-Z*zp)+N*(N-1)/2*5/8*zp
at=5/196.9666*6.02214e23; H=4.3597447e-18; t=4.184e9
for nm,f,Ereal in(('rel',E,-19040.),('nonrel',Enr,-17865.4)):
    o=minimize_scalar(f,bounds=(20,75),method='bounded'); d=Ereal-o.fun
    print(nm,'Zeff',o.x,'E',o.fun,'release Ha',d,'t TNT',d*H*at/t,'<r> pm',1.5/o.x*52.9)
# white dwarf radius, 0.54 Msun nonrel approx (Nauenberg)
m=0.54/1.435; R=0.01125*np.sqrt(m**(-2/3)-m**(2/3)); print('WD R/Rearth',R*109.2)
