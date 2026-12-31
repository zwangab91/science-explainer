import numpy as np,json
from scipy.integrate import solve_ivp,cumulative_trapezoid
from scipy.optimize import brentq
G=6.6743e-8;c=2.99792458e10;Ms=1.98841e33;GM=1.32712e26;hb=1.054572e-27;me=9.10938e-28;mn=1.674927e-24;mu=1.660539e-24
out={}
# ---- white dwarf: cold ideal electron gas (Chandrasekhar), mu_e=2, Newtonian + GR(TOV)
A=me**4*c**5/(24*np.pi**2*hb**3);B=2*mu*(me*c/hb)**3/(3*np.pi**2)
P=lambda x:A*(x*(2*x*x-3)*np.sqrt(1+x*x)+3*np.arcsinh(x))
xg=np.logspace(-3,3,6000);Pg=np.array([A*8/5*x**5*(1-5/14*x*x) if x<.02 else P(x) for x in xg]);rg=B*xg**3
def star(Pc,rho,gr=1,rmax=3e9,eps=None):
    e=eps or rho;s=1/c**2 if gr else 0
    def f(r,y):
        p,m=y
        if p<=0: return [0,0]
        R=e(p);return [-G*(R+p*s)*(m+4*np.pi*r**3*p*s)/(r*r*(1-2*G*m*s/r)),4*np.pi*r*r*R]
    ev=lambda r,y:y[0]-Pc*1e-9;ev.terminal=True
    r0=1e2;s_=solve_ivp(f,[r0,rmax],[Pc,4/3*np.pi*r0**3*e(Pc)],events=ev,rtol=1e-8,atol=[Pc*1e-13,1e20],method='RK45')
    return s_.t[-1]/1e5,s_.y[1,-1]/Ms,s_
wr=lambda p:np.exp(np.interp(np.log(p),np.log(Pg),np.log(rg)))
W=[]
for x in np.logspace(-.6,2.6,90):
    a=star(P(x),wr,0);W.append((x,B*x**3,a[0],a[1]))
W=np.array(W);np.save('assets/wd.npy',W);print('Newton limit',W[:,3].max())
g=[star(P(x),wr,1)[:2] for x in np.logspace(0,2,60)];print('GR limit',max(q[1] for q in g))
R=lambda M:np.interp(M,W[:,3],W[:,2])
for M in(.54,1.018,1.2,1.3,1.4,1.44):
    x=np.interp(M,W[:,3],W[:,0]);print('WD M',M,'R',R(M),'xc',x,'vF/c centre',x/np.hypot(1,x),'rho_c',B*x**3)
RS=.008098*695700;print('Sirius B R km',RS,'diam',2*RS,'g/ge',GM*1.018/(RS*1e5)**2/980.665,'mean rho',1.018*Ms/(4/3*np.pi*(RS*1e5)**3),'breakup P s',2*np.pi*np.sqrt((RS*1e5)**3/(GM*1.018)))
print('densest WD ~1.36: breakup',2*np.pi*np.sqrt((R(1.38)*1e5)**3/(GM*1.38)))
# thermal share: kT/EF for Sirius B core ~ 2.5e7 K
x=np.interp(1.018,W[:,3],W[:,0]);EF=(np.hypot(1,x)-1)*511e3;print('EF keV',EF/1e3,'kT keV at 2.5e7K',8.617e-5*2.5e7/1e3)
# ---- free neutrons only (Oppenheimer-Volkoff)
An=mn**4*c**5/(24*np.pi**2*hb**3);Pn=lambda x:An*(x*(2*x*x-3)*np.sqrt(1+x*x)+3*np.arcsinh(x))
en=lambda x:3*An*(x*(2*x*x+1)*np.sqrt(1+x*x)-np.arcsinh(x))/c**2
x=np.logspace(-1.7,1.5,3000);pn=np.array([An*8/5*q**5 if q<.02 else Pn(q) for q in x]);ee=en(x)
fe=lambda p:np.exp(np.interp(np.log(p),np.log(pn),np.log(ee)))
o=[star(Pn(q),fe,1,1e7)[:2] for q in np.linspace(.3,1.8,40)];k=max(o,key=lambda q:q[1]);print('free neutron max',k)
# ---- realistic: ENG piecewise polytrope (Read et al 2009) with SLy crust
def eos(lp1,g1,g2,g3):
    K0=[6.80110e-9,1.06186e-6,5.32697e1,3.99874e-8];g0=[1.58425,1.28733,.62223,1.35692];r0=[2.44034e7,3.78358e11,2.62780e12]
    p1=10**lp1;r1=10**14.7;r2=1e15;K1=p1/r1**g1/c**2;Kc=K0[3]
    rb=(Kc/K1)**(1/(g1-g0[3]));Ks=K0+[K1,K1*r1**(g1-g2)];Ks.append(Ks[-1]*r2**(g2-g3));gs=g0+[g1,g2,g3];rs=r0+[rb,r1,r2]
    r=np.logspace(5,16,8000);i=np.searchsorted(rs,r);Ks=np.array(Ks);gs=np.array(gs);p=Ks[i]*r**gs[i]*c**2
    e=[];a=0
    for j in range(7):
        if j: a=a+Ks[j-1]/(gs[j-1]-1)*rs[j-1]**(gs[j-1]-1)-Ks[j]/(gs[j]-1)*rs[j-1]**(gs[j]-1)
        e.append(a)
    ep=(1+np.array(e)[i])*r+Ks[i]/(gs[i]-1)*r**gs[i];return r,p,ep
r,p,ep=eos(34.437,3.514,3.130,3.168)
fe=lambda q:np.exp(np.interp(np.log(q),np.log(p),np.log(ep)));N=[]
for rc in np.logspace(14.55,15.5,70):
    a=star(np.exp(np.interp(np.log(rc),np.log(r),np.log(p))),fe,1,5e6);N.append((rc,a[0],a[1]))
N=np.array(N);np.save('assets/ns.npy',N);i=N[:,2].argmax();print('ENG max',N[i])
for M in(1.2,1.4,1.44,1.6,2.0,2.2): print('NS',M,np.interp(M,N[:i+1,2],N[:i+1,1]))
def boost(rc):
    a=star(np.exp(np.interp(np.log(rc),np.log(r),np.log(p))),fe,1,5e6)[2];R=a.t;q=a.y[0];m=a.y[1];e=fe(np.maximum(q,1e20))
    A1=1+4*np.pi*R**3*q/(m*c*c);A2=1+q/(e*c*c);A3=1/(1-2*G*m/R/c**2);j=np.argmin(abs(R-R[-1]/2));return A1[2],A2[2],A3[2],A1[j],A2[j],A3[j]
for M in(1.4,2.2): print('gravity boosts (centre: pressure,inertia,curve ; half radius)',M,boost(np.interp(M,N[:i+1,2],N[:i+1,0])))
print('NS breakup Hz 1.44:',np.sqrt(GM*1.44/(np.interp(1.44,N[:i+1,2],N[:i+1,1])*1e5)**3)/2/np.pi)
print('Schwarz diam 2.24 km',2*2*GM*N[i,2]/c**2/1e5)
print('neutron Fermi v at 2x nuclear', (3*np.pi**2*.32e39)**(1/3)*hb/(mn*c))
