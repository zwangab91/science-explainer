# independent: Co-60 beta spectrum, relativistic Coulomb wave Fermi function evaluated at R, allowed shape; hemisphere split
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
me=510.99895;a=1/137.035999
def F(Z,W,R):
    p=np.sqrt(W*W-1);g=np.sqrt(1-(a*Z)**2);y=a*Z*W/p
    return 2*(1+g)*(2*p*R)**(-2*(1-g))*np.exp(np.pi*y)*abs(gamma(g+1j*y))**2/gamma(2*g+1)**2
R=1.2*60**(1/3)/386.159
for Q in (317.05,318.2):
    W0=Q/me+1
    f=lambda W:F(28,W,R)*np.sqrt(W*W-1)*W*(W0-W)**2
    I=lambda h:quad(lambda W:f(W)*h(W),1+1e-7,W0,limit=400)[0]
    n=I(lambda W:1);T=I(lambda W:(W-1)*me)/n;b=I(lambda W:np.sqrt(1-1/W**2))/n
    print(Q,'meanT %.1f keV  <v/c> %.3f'%(T,b),'hemisphere split P=1: %.1f/%.1f'%(50*(1+b/2),50*(1-b/2)),' P=.6: %.1f/%.1f'%(50*(1+.3*b),50*(1-.3*b)))
print('counter ratio: Wu P~.6..65 v/c~.6 -> asym', .6*.6,.65*.6)
