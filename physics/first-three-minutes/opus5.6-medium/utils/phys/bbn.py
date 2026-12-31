"""First-principles Big Bang nucleosynthesis: Friedmann eq + e+e- annihilation + Born weak rates + REACLIB network."""
import numpy as np,json,warnings;warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.interpolate import interp1d
import pynucastro as pyna
me=.51099895;MeVK=1.160451812e10;hbar=6.582119569e-22;G_=6.70883e-45 # MeV^-2
Mpl=G_**-.5;eta=6.12e-10;tau=878.4;Q=1.29333;Neff=3.044;NA=6.02214076e23;hc=1.973269804e-11 # MeV cm
z3=1.2020569
u,wu=np.polynomial.laguerre.laggauss(60)
def ee(T): # rho,P of e+-
    z=me/T;y=np.linspace(0,40+0*T,4000);E=np.sqrt(y*y+z*z);f=1/(np.exp(E)+1);dy=y[1]
    return 4/(2*np.pi**2)*T**4*np.sum(y*y*E*f)*dy,4/(6*np.pi**2)*T**4*np.sum(y**4/np.maximum(E,1e-9)*f)*dy
T=np.exp(np.linspace(np.log(150.),np.log(.004),1500))   # photon temperature, MeV
r=np.array([ee(x) for x in T]);rg=np.pi**2/15*T**4;s=(4/3*rg+r.sum(1))/T            # em entropy
a=(s/(s[0]))**(-1/3.);a=a*T[0];             # a normalised so T_nu=1/a (decoupled well before annihilation)
Tn=1/ (a)*T[0]**2/T[0];Tn=T[0]*(T[0]/a)
rn=7/8*np.pi**2/15*Neff*Tn**4;rho=rg+r[:,0]+rn     # (muons, pions ignored: only affects t<1 ms; early times from Husdal table)
H=np.sqrt(8*np.pi*G_*rho/3)/hbar;lt=np.log(a)
t=cumulative_trapezoid(1/H,lt,initial=0)+.5/H[0]
# ---- weak rates, normalised to neutron lifetime
def lam(Tg,Tv):
    e=np.linspace(me,Q,4000);
    K=np.trapezoid(e*np.sqrt(e*e-me*me)*(Q-e)**2*F(e),e)
    E=np.concatenate([-np.linspace(me,me+60*max(Tg,.05),6000)[::-1],np.linspace(me,me+60*max(Tg,.05),6000)]);p=np.sqrt(E*E-me*me)
    fe=lambda x:1/(np.exp(np.clip(x/Tg,-700,700))+1);fv=lambda x:1/(np.exp(np.clip(x/Tv,-700,700))+1)
    w=np.abs(E)*p*(E-Q)**2*np.where(E>0,F(np.abs(E)),1.)
    # n + (nu) -> p + e : electron energy E, neutrino energy E-Q (negative = emitted antinu); E<0 = absorbed positron
    a_=w*(1-fe(E))*fv(E-Q);b_=w*fe(E)*(1-fv(E-Q));N=6000
    I=lambda y:np.trapezoid(y[:N],E[:N])+np.trapezoid(y[N:],E[N:])
    return I(a_)/K/tau,I(b_)/K/tau
def F(E):
    b=np.sqrt(np.maximum(1-(me/E)**2,1e-8));x=2*np.pi/137.036/b;return x/(1-np.exp(-x))
W=np.array([lam(x,y) for x,y in zip(T,Tn)])
i0=np.searchsorted(-T,-8.) # start at 8 MeV
iT=interp1d(t,np.log(T),kind='cubic');inp=interp1d(np.log(t),np.log(np.maximum(W[:,0],1e-300)));ipn=interp1d(np.log(t),np.log(np.maximum(W[:,1],1e-300)))
# ---- nuclear network
names=['n','p','d','t','He3','He4','Li7','Be7'];lib=pyna.ReacLibLibrary().linking_nuclei(names)
nu=[pyna.Nucleus(x) for x in names];A=np.array([x.A for x in nu]);B=np.array([0,0,2.224566,8.481798,7.718043,28.29566,39.24,37.60]);g=np.array([2,2,3,2,2,1,4,4])
R=[]
for q in lib.get_rates():
    rr=[nu.index(x) for x in q.reactants];pp=[nu.index(x) for x in q.products]
    if q.weak or q.Q<0 or len(rr)!=2: continue
    R.append((q,rr,pp))
print(len(R),'forward rates; reverse from detailed balance')
from math import factorial
from collections import Counter
MN=939.565-np.r_[0,1.29333,0,0,0,0,0,0]
Tg=np.exp(np.linspace(np.log(.004),np.log(8.),700));KF=[]
nb=lambda TT:eta*2*z3/np.pi**2*(TT/hc)**3 # cm^-3
def lnY_nse(TT): # log coefficient: Y_i = c_i Yn^N Yp^Z
    n=nb(TT);lq=lambda M:1.5*np.log(M*TT/(2*np.pi)/hc**2);l=[]
    for i,x in enumerate(nu): l.append(np.log(g[i])+lq(938.92*A[i]-B[i]) - A[i]*(np.log(2)+lq(938.92)) + B[i]/TT+(A[i]-1)*np.log(n))
    return np.array(l)
LN=np.array([lnY_nse(x) for x in Tg])
rows=[]
for q,rr,pp in R:
    k=np.array([q.eval(min(x*MeVK,1e10)) for x in Tg])            # N_A<sv>
    rh=nb(Tg)/NA;kf=k*rh                                          # per (Y Y)
    lr=LN[:,rr].sum(1)-LN[:,pp].sum(1)                            # kf*Prod Yr = kb*Prod Yp at equilibrium
    ident=lambda l:np.prod([factorial(c) for c in Counter(l).values()])
    lkb=np.log(np.maximum(kf,1e-300))+lr;rows.append((rr,pp,np.log(np.maximum(kf,1e-300))-np.log(ident(rr)),np.clip(lkb-np.log(ident(rr)),-690,200)))
lTg=np.log(Tg);KA=np.array([x[2] for x in rows]);KB=np.array([x[3] for x in rows])
S=np.zeros((8,len(rows)))
for j,(rr,pp,_,_) in enumerate(rows):
    for i in rr:S[i,j]-=1
    for i in pp:S[i,j]+=1
RR=[r_[0] for r_ in rows];PP=[r_[1] for r_ in rows]
def rates(lT):
    x=np.clip((lT-lTg[0])/(lTg[1]-lTg[0]),0,len(lTg)-1.001);i=int(x);f=x-i
    return np.exp(KA[:,i]*(1-f)+KA[:,i+1]*f),np.exp(KB[:,i]*(1-f)+KB[:,i+1]*f)
def wk(tt): return float(np.exp(inp(np.log(tt)))),float(np.exp(ipn(np.log(tt))))
def rhs(tt,Y):
    a_,b_=rates(float(iT(tt)));f=np.array([a_[j]*np.prod(Y[RR[j]])-b_[j]*np.prod(Y[PP[j]]) for j in range(len(RR))]);d=S@f;w,v=wk(tt);x=-w*Y[0]+v*Y[1];d[0]+=x;d[1]-=x;return d
def jac(tt,Y):
    a_,b_=rates(float(iT(tt)));J=np.zeros((8,8))
    for j in range(len(RR)):
        for L,k in((RR[j],a_[j]),(PP[j],-b_[j])):
            for m in range(len(L)): J[:,L[m]]+=S[:,j]*k*np.prod([Y[L[z]] for z in range(len(L)) if z!=m])
    w,v=wk(tt);J[0,0]-=w;J[1,0]+=w;J[0,1]+=v;J[1,1]-=v;return J
x0=np.exp(-Q/T[i0]);Y0=np.zeros(8);Y0[0]=x0/(1+x0);Y0[1]=1/(1+x0)
c=np.exp(lnY_nse(T[i0]));Y0[2]=c[2]*Y0[0]*Y0[1]
te=np.exp(np.linspace(np.log(t[i0]),np.log(2e4),900));te[0]=t[i0]
so=solve_ivp(rhs,(t[i0],2.0e4),Y0,method='BDF',jac=jac,t_eval=te,rtol=1e-6,atol=1e-14);print(so.message)
Y=so.y.T;Tk=np.exp(iT(te))
print('nucleons conserved',(Y*A).sum(1).min(),(Y*A).sum(1).max())
print('Yp',4*Y[-1,5],'D/H',Y[-1,2]/Y[-1,1],'He3/H',(Y[-1,4]+Y[-1,3])/Y[-1,1],'Li7/H',(Y[-1,6]+Y[-1,7])/Y[-1,1])
def at(tt): return [float(np.interp(tt,te,Y[:,i])) for i in range(8)]
print('   t   T(1e9K)  n/p   neutrons free, n in He4, D')
for tt in(.1,.5,1,2,3,5,10,20,30,60,90,120,150,180,200,220,226,240,260,300,400,600,1000,3000):
    y=at(tt);print(f'{tt:7.1f} {np.exp(iT(tt))*MeVK/1e9:7.3f} n:p=1:{y[1]/max(y[0],1e-30):9.2f} Xn {y[0]:.4f} He4mass {4*y[5]:.4f} D {y[2]:.2e} rho_b {eta*2*z3/np.pi**2*(np.exp(iT(tt))/hc)**3*1.674e-24*1e3:.3e} kg/m3 rho_tot {np.interp(tt,t,rho)/hc**3*1.78266e-27*1e3*1e3 if 0 else np.interp(tt,t,rho)/hc**3*1.78266e-27*1e3:.3e}kg/m3')
X4=4*Y[:,5];print('He4 production peak t',te[np.argmax(np.gradient(X4,te))],'half',np.interp(X4[-1]/2,X4,te),'10%',np.interp(X4[-1]*.1,X4,te),'90%',np.interp(X4[-1]*.9,X4,te))
json.dump(dict(t=te.tolist(),T9=(Tk*MeVK/1e9).tolist(),Y=Y.tolist()),open('bbn.json','w'))
np.savez('therm.npz',t=t,T=T,Tn=Tn)
