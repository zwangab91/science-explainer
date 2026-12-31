"""Derives every number shown in the film. Units: GeV, fm. hbar*c = 0.1973270 GeV fm."""
import numpy as np,json
from math import pi,log
HC=.1973269804; z3=1.2020569
GEVFM_N=1.602176634e-10/1e-15; g=9.80665
# --- 1. QCD running coupling: 4-loop MSbar, alpha_s(mZ)=0.1180 (PDG), thresholds at mb(mb)=4.18, mc(mc)=1.27, mt=163
def beta(a,nf):
    b0=(33-2*nf)/(12*pi);b1=(153-19*nf)/(24*pi**2);b2=(2857-5033*nf/9+325*nf**2/27)/(128*pi**3)
    b3=((149753/6+3564*z3)-(1078361/162+6508/27*z3)*nf+(50065/162+6472/81*z3)*nf**2+1093/729*nf**3)/(4*pi)**4
    return -a*a*(b0+b1*a+b2*a*a+b3*a**3)
def run(a,q0,q1,nf,n=1500):
    h=2*log(q1/q0)/n
    for _ in range(n):
        k1=beta(a,nf);k2=beta(a+h*k1/2,nf);k3=beta(a+h*k2/2,nf);k4=beta(a+h*k3,nf);a+=h*(k1+2*k2+2*k3+k4)/6
    return a
mz,mb,mc,mt=91.1880,4.18,1.27,163.
def alphas(Q,az=.1180):
    if Q>mt: a=run(az,mz,mt,5);a*=1-11/72*(a/pi)**2;return run(a,mt,Q,6)
    if Q>=mb: return run(az,mz,Q,5)
    a=run(az,mz,mb,5);a*=1+11/72*(a/pi)**2
    if Q>=mc: return run(a,mb,Q,4)
    a=run(a,mb,mc,4);a*=1+11/72*(a/pi)**2;return run(a,mc,Q,3)
print('alpha_s(m_tau=1.777) =',round(alphas(1.777),4),'(PDG tau average 0.312 +- 0.015 expected)')
# data vs prediction (5-flavour running, as both experiments use)
H1=[[7.4,.1829,.0119],[10.1,.1705,.0096],[13.3,.16,.0091],[17.2,.1486,.0065],[20.1,.1454,.0062],[24.5,.146,.0053],[29.3,.1358,.0064],[36,.1328,.006],[49,.129,.0037],[77.5,.1139,.0061]]
CMS=[[103.06,.116,.0013],[266.63,.1019,.0009],[464.31,.0947,.0009],[753.66,.0898,.0008],[1600.5,.0821,.0009]]
f5=lambda Q:run(.1180,mz,Q,5)
for n,D in(('H1',H1),('CMS',CMS)):print(n,'pulls',[round((a-f5(q))/e,2) for q,a,e in D])
print('drop H1 7.4 -> CMS 1600 GeV:',round(1-.0821/.1829,3),'predicted',round(1-f5(1600.5)/f5(7.4),3))
# --- 2. QED running: leptons exact one-loop asymptotic, hadrons normalised to 1/alpha(mZ)=128.936
a0=1/137.035999;ml=[.000510999,.1056584,1.77686]
from scipy.integrate import quad
def loop(Q,m):return quad(lambda x:2*a0/pi*x*(1-x)*np.log(1+x*(1-x)*Q*Q/m/m),0,1)[0]
qk=[(3*4/9,1),(3/9,1),(3/9,1.5),(3*4/9,None),(3/9,None)]
def had(Q,mu):return 3*4/9*loop(Q,mu)+3/9*loop(Q,mu)+3/9*loop(Q,mu*1.6)+3*4/9*loop(Q,1.5)+3/9*loop(Q,4.6)
from scipy.optimize import brentq
lep=lambda Q:sum(loop(Q,m) for m in ml)
tgt=1-128.936*a0;mu=brentq(lambda m:lep(mz)+had(mz,m)-tgt,.02,1)
qed=lambda Q:a0/(1-lep(Q)-had(Q,mu))
print('d_alpha leptons at mZ',round(lep(mz),5),'(literature 0.0315)  light-quark eff. mass',round(mu,3))
print('1/alpha(mZ)',round(1/qed(mz),3),'increase',round(qed(mz)/a0-1,4),' distance hc/mZ =',round(HC/mz,5),'fm = 1/',round(1.68/(HC/mz)),'of proton width')
# --- 3. static force between quark and antiquark, lattice inputs (TUMQCD 2206.03156)
r0=.4547;sr0=1.077;A=1.65-sr0**2;sig=(sr0/r0)**2*HC
F=lambda r:A*HC/r**2+sig
ton=lambda f:f*GEVFM_N/g/1000
print('A',round(A,3),'string tension',round(sig,3),'GeV/fm =',round(ton(sig),1),'t; alt fit',round(ton((1.110/r0)**2*HC),1),'t; Bulava et al.',round(ton(.0229/.06426**2*HC),1),'t')
for r in(.1,.2,.33,.4,.8,1.224):print(' r',r,'fm  F',round(ton(F(r)),1),'t   1/r^2 law from .33:',round((.33/r)**2,3))
print('energy in cord between .33 and 1.224 fm:',round(quad(F,.33,1.224)[0],2),'GeV ; string breaking 1.224 fm =',round(1.224/1.68,2),'proton widths')
# --- 4. grip / motion energy: potential C_F alpha hc/r over kinetic hc/r
for r in(.2,.01,.0002):print(' r',r,'Q',round(HC/r,1),'alpha_s',round(alphas(HC/r),3),'grip/energy',round(4/3*alphas(HC/r),3))
# export log tables
rs=np.logspace(np.log10(.2),np.log10(1.2e-4),160);re=np.logspace(3,np.log10(HC/mz),160)
json.dump(dict(rq=list(rs),aq=[alphas(HC/r) for r in rs],re=list(re),ae=[qed(HC/r) for r in re],Q=list(np.geomspace(5,2200,161)),as5=[f5(q) for q in np.geomspace(5,2200,161)],A=A*HC,sig=sig,tperGeVfm=ton(1)),open('web/phys.json','w'))
print('scale ratios: cell 10um/atom',10e-6/.15e-9,' atom/carbon nucleus',.15e-9/(2*2.47e-15*(5/3)**.5))
