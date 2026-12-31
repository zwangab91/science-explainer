import numpy as np
from numpy.polynomial.laguerre import laggauss
hb=1.054571817e-34;c=2.99792458e8;kB=1.380649e-23;e=1.602176634e-19
wp=9.0*e/hb; g=0.035*e/hb
# six-oscillator gold (Decca/Mostepanenko, Drude + 6 osc) eV
osc=[(7.091,3.05,0.75),(41.46,4.15,1.85),(2.700,5.4,1.0),(154.7,8.5,7.0),(44.55,13.5,6.0),(309.6,21.5,9.0)]
def eps(xi,model='drude',core=True):
    x=xi*hb/e
    s=1+ (81/(x*(x+0.035)) if model=='drude' else 81/x**2)
    if core: s+=sum(f/(w*w+x*x+gg*x) for f,w,gg in osc)
    return s
x,w=laggauss(60)
def P(a,T=300,model='drude',core=True,ideal=False):
    tot=0
    n=0
    while True:
        xi=2*np.pi*n*kB*T/hb
        # integrate over q from xi/c to inf ; y=2 a q
        y0=2*a*xi/c
        y=y0+x; q=y/(2*a)
        if ideal: r2=[np.ones_like(q)]*2
        elif n==0:
            if model=='drude': r2=[np.ones_like(q),np.zeros_like(q)]
            else:
                K=np.sqrt(q*q+wp**2/c**2); r2=[np.ones_like(q),((q-K)/(q+K))**2]
        else:
            ep=eps(xi,model,core); K=np.sqrt(q*q+(ep-1)*xi**2/c**2)
            r2=[((ep*q-K)/(ep*q+K))**2,((q-K)/(q+K))**2]
        f=sum(q*q*R/(np.exp(np.minimum(y,600))-R) for R in r2)
        # int q^2 dq R/(e^y-R) ; Laguerre weights e^-x
        I=np.sum(w*np.exp(x)*f)/(2*a)
        t=(0.5 if n==0 else 1)*I
        tot+=t; n+=1
        if n>5 and t<1e-7*tot: break
    return kB*T/np.pi*tot
for a in [12,15,22,27,31,46,97]:
    A=a*1e-9
    print(a,'nm ideal T=0 %.4g Pa'%(np.pi**2*hb*c/240/A**4),'gold Drude %.4g'%P(A),'plasma %.4g'%P(A,model='plasma'),'nocore %.4g'%P(A,core=False),'atm frac %.4g'%(P(A)/101325))
print('8 sheets 80gsm A: %.2f Pa'%(8*0.08*9.81),'75gsm %.2f'%(8*.075*9.81))
