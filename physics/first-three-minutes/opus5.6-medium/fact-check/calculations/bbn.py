# independent check: age-temperature with e+- annihilation (decoupled nu), Born weak rates, n:p, then helium from n fraction at T~0.07-0.08 MeV
import numpy as np
G=6.6743e-11;c=2.99792458e8;hb=1.054571817e-34;MeV=1.602176634e-13;kB=1.380649e-23
K=MeV/kB
x,w=np.polynomial.laguerre.laggauss(48)
me=.51099895;Q=1.293332
def rp(T): # e+- energy, pressure (MeV^4) 4 dof
    p=x*T;E=np.sqrt(p*p+me*me);f=1/(np.exp(np.minimum(E/T,700))+1)
    W=w*np.exp(x)*T
    return 2/np.pi**2*np.sum(W*p*p*E*f), 2/np.pi**2*np.sum(W*p**4/(3*E)*f)
def ent(T): r,P=rp(T); return 4*np.pi**2/45*T**3+(r+P)/T
def Tnu(T): return T*( ent(T)/T**3/(2*np.pi**2/45*(2+3.5)))**(1/3)
u=MeV**4/(hb*c)**3 # J/m3 per MeV^4
Ts=np.geomspace(20,.01,4000)
rho=np.array([np.pi**2/15*T**4+rp(T)[0]+7/8*np.pi**2/15*3*Tnu(T)**4 for T in Ts])
H=np.sqrt(8*np.pi*G/3*rho*u/c**2); s=np.array([ent(T) for T in Ts])
lna=-np.log(s)/3; dt=np.diff(lna)/(.5*(H[1:]+H[:-1])); t=np.concatenate([[1/(2*H[0])],1/(2*H[0])+np.cumsum(dt)])
# weak rates Born
tau=878.4
def lam(T,Tn):
    # n->p : integrate over electron energy; phase space normalised by free decay
    e=np.linspace(me+1e-6,me+1e-6+40*T+5,3000);
    def F(ex): return 1/(np.exp(np.clip(ex,-700,700))+1)
    p=np.sqrt(e*e-me*me)
    # n+nu->p+e-: Ev=e-Q ; n->p e nu : Ev=Q-e ; n e+ -> p nubar Ev=e+Q
    np_=np.where(e>Q,p*e*(e-Q)**2*F((e-Q)/Tn)*(1-F(e/T)),p*e*(Q-e)**2*(1-F(e/T))*(1-F((Q-e)/Tn))) + p*e*(e+Q)**2*F(e/T)*(1-F((e+Q)/Tn))
    pn_=np.where(e>Q,p*e*(e-Q)**2*F(e/T)*(1-F((e-Q)/Tn)),p*e*(Q-e)**2*F(e/T)*F((Q-e)/Tn)) + p*e*(e+Q)**2*F((e+Q)/Tn)*(1-F(e/T))
    return np.trapezoid(np_,e),np.trapezoid(pn_,e)
e=np.linspace(me,Q,4000);I0=np.trapezoid(np.sqrt(e*e-me*me)*e*(Q-e)**2,e)*1.03887*1.0 # crude coulomb+rad ~ 1.6887/1.6333? 
I0=np.trapezoid(np.sqrt(e*e-me*me)*e*(Q-e)**2,e)
idx=np.arange(0,4000,4); L=np.array([lam(Ts[i],Tnu(Ts[i])) for i in idx])/(I0*tau)
X=1/(1+np.exp(Q/Ts[0]));out=[]
for k in range(len(idx)-1):
    d=t[idx[k+1]]-t[idx[k]]; a,b=.5*(L[k]+L[k+1]); eq=b/(a+b); X=eq+(X-eq)*np.exp(-(a+b)*d); out.append((t[idx[k+1]],Ts[idx[k+1]]*K,X))
out=np.array(out)
f=lambda tt:(np.interp(tt,out[:,0],out[:,1]),np.interp(tt,out[:,0],out[:,2]))
for tt in (1,60,120,180,200,222,240,291): T,X=f(tt); print('t=%g s T=%.3g K n:p = 1:%.2f  Y=2X=%.3f'%(tt,T,(1-X)/X,2*X))
# quark era: T(10us),19us: t = sqrt(45 hb^3c^5/(16 pi^3 G g))/T^2
for tt,g in ((1e-5,61.75),(1e-5,40),(1.9e-5,40),(1.9e-5,17.25)):
    T4=3*c**2/(32*np.pi*G*tt**2)/(np.pi**2/30*g*u); print('t',tt,'g*',g,'T=%.3g K = %.0f MeV'%(T4**.25*K,T4**.25))
# observable radius at 1 s
T1=f(1)[0]; a1=2.7255/T1*( (4/11)*(2+3.5)*1/2*ent(T1/K)/(T1/K)**3/(2*np.pi**2/45*5.5) )**(-1/3)
# entropy: a^3 s = const ; s0 photon-e part = 4pi2/45 T0^3
a1=((4*np.pi**2/45*(2.7255/K)**3)/ent(T1/K))**(1/3); print('a(1s)',a1,'radius ly',46.5e9*a1)
# baryon density at 180 s, 240
for tt in (180,240):
    T=f(tt)[0]; a=((4*np.pi**2/45*(2.7255/K)**3)/ent(T/K))**(1/3); rb=.02237*1.878e-26/a**3; print(tt,'rho_b kg/m3',rb,'photon kg/m3',np.pi**2/15*(T/K)**4*u/c**2)
