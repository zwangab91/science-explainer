"""Every number in the film, from formulas + published inputs."""
import numpy as np
GF=1.1663787e-5; hc2=0.3893794e-27 # GeV^-2 ; GeV^2 cm^2
s2=0.2386; me=.51099895; NA=6.02214e23
# ---- fluxes B16-GS98 (Vinyoles+ 2017) cm^-2 s^-1, spectra: allowed beta shape / lines
def beta(Q,n=4000):
    E=np.linspace(1e-4,Q-1e-6,n);T=Q-E;W=T+me;p=np.sqrt(W*W-me*me);f=E*E*W*p;f/=np.trapezoid(f,E);return E,f
def line(E0): return np.array([E0]),None
src={'pp':(5.98e10,beta(.420)),'pep':(1.44e8,line(1.442)),'Be7a':(4.93e9*.897,line(.862)),'Be7b':(4.93e9*.103,line(.384)),
 'B8':(5.46e6,beta(14.6)),'N13':(2.78e8,beta(1.199)),'O15':(2.05e8,beta(1.732))}
tot=sum(v[0] for v in src.values())
def avg(sp,g):
    E,f=sp;y=np.array([g(e) for e in E]) if f is None else g(E);return float(np.ravel(y)[0]) if f is None else float(np.trapezoid(y*f,E))
def cevns(E,Z,N): # low-q limit: sigma=GF^2/4pi Qw^2 E^2 (integrating 1-MT/2E^2 up to 2E^2/M)
    Q=N-Z*(1-4*s2);return GF**2/(4*np.pi)*Q*Q*(E*1e-3)**2*hc2
def nue(E,el): # tree level nu-e, total
    E=np.atleast_1d(E).astype(float);gL=(.5 if el else -.5)+s2;gR=s2;Tm=2*E*E/(2*E+me);k=2*GF**2*me*1e-3/np.pi*1e-3*hc2 # per MeV
    I=gL**2*Tm+gR**2*E/3*(1-(1-Tm/E)**3)-gL*gR*me*Tm**2/(2*E*E);return k*I
Pee=lambda n:.33 if n=='B8' else .55
def el(n,sp):return Pee(n)*avg(sp,lambda e:nue(e,1))+(1-Pee(n))*avg(sp,lambda e:nue(e,0))
print('total flux %.3e'%tot)
ne100=3.307e31 # e- per 100 t (Borexino)
for n in('pp','Be7a'):print(n,'rate cpd/100t %.1f'%(src[n][0]*el(n,src[n][1])*ne100*86400),'(Borexino pp 134+-10; 7Be 862+384 48.3)')
Epp=avg(src['pp'][1],lambda e:e);print('mean pp E',Epp)
A={'H':(1,0,1.008),'C':(6,6.01,12.011),'N':(7,7,14.007),'O':(8,8,15.999),'Mg':(12,12.3,24.305),'Si':(14,14.1,28.086),'Fe':(26,29.9,55.845),'Ca':(20,20.1,40.08),'Al':(13,14,26.98),'Ni':(28,30.7,58.69),'P':(15,16,30.97),'S':(16,16.1,32.06),'Pb':(82,125.2,207.2)}
# mean square: use isotope mean N (spread negligible)
def perg(mix,names=None,shape=None):
    """flux-weighted (sum flux*sigma)/flux per gram, split nucleus/electron"""
    cn=ce=0;F=0
    for n,(fl,sp) in src.items():
        if names and n not in names:continue
        F+=fl;E2=avg(sp,lambda e:np.asarray(e)**2);e_=el(n,sp)
        for a,w in mix.items():
            Z,N,m=A[a];cn+=fl*w/m*NA*cevns(1.,Z,N)*E2;ce+=fl*w/m*NA*Z*e_
    return cn/F,ce/F
mantle=dict(O=.44,Mg=.228,Si=.21,Fe=.0626,Ca=.0253,Al=.0235);core=dict(Fe=.86,Ni=.05,Si=.06,O=.03)
def prem(r):
    x=r/6371
    for R,c in((1221.5,(13.0885,0,-8.8381)),(3480,(12.5815,-1.2638,-3.6426,-5.5281)),(5701,(7.9565,-6.4761,5.5283,-3.0807)),(5771,(5.3197,-1.4836)),(5971,(11.2494,-8.0298)),(6151,(7.1089,-3.8045)),(6346.6,(2.691,.6924)),(6356,(2.9,)),(6368,(2.6,)),(6371.1,(1.02,))):
        if r<=R:return sum(k*x**i for i,k in enumerate(c))
r=np.linspace(0,6371,60001);rho=np.array([prem(q) for q in r]);col=lambda a,b:2*np.trapezoid(np.where((r>=a)&(r<b),rho,0),r)*1e5
cc,cm=col(0,3480),col(3480,6372);print('column core %.3g mantle %.3g g/cm2'%(cc,cm))
P=0
for nm,m,c in(('core',core,cc),('mantle',mantle,cm)):
    a,b=perg(m);print(nm,'P nucleus %.2e electron %.2e'%(a*c,b*c));P+=(a+b)*c
print('P(any knock) full diameter %.2e -> 1 in %.3g ; of 6.0e10..%.2e: %.2f..%.2f'%(P,1/P,tot,6e10*P,tot*P))
Ppp=sum(sum(perg(m,['pp']))*c for m,c in((core,cc),(mantle,cm)));print('pp only: 1 in %.3g; of 6e10 %.2f'%(1/Ppp,6e10*Ppp))
for nm in(None,['pp']):
    a,b=perg({'Pb':1.},nm);l=1/((a+b)*11.34)/9.4607e17;print('lead',nm or 'all solar','mfp %.2f ly, half %.2f ly (nucleus share %.2f), electrons only mfp %.0f ly'%(l,l*np.log(2),a/(a+b),1/(b*11.34)/9.4607e17))
# half thickness averaging over the pp spectrum properly
E,f=src['pp'][1];sg=NA/207.2*11.34*(cevns(1.,82,125.2)*E**2+82*(.55*nue(E,1)+.45*nue(E,0)))
def surv(L):return np.trapezoid(f*np.exp(-sg*L*9.4607e17),E)
lo,hi=.1,200
for _ in range(60):
    m=(lo+hi)/2;lo,hi=(m,hi) if surv(m)>.5 else (lo,m)
print('lead: half of a pp beam still untouched at %.2f ly; survive 4.24 ly: %.3f'%(lo,surv(4.246)))
E1=.3;s=NA/207.2*11.34*(cevns(1.,82,125.2)*E1**2);print('E=0.3 MeV half thickness %.2f ly'%(np.log(2)/s/9.4607e17))
body=dict(O=.65,C=.18,H=.10,N=.03,Ca=.015,P=.012,S=.003)
a,b=perg(body);M=7e4;print('70 kg body per week: nuclei %.2f electrons %.2f ; Borexino-scaled e- %.2f'%(a*M*tot*604800,b*M*tot*604800,(134+48.3+2.5)*7e-4*7))
print('through lying body 0.7 m2: %.2e /s'%(tot*7e3))
c=299792.458;print('Sun radius %.2f s; AU %.1f s; Earth %.4f s'%(695700/c,1.495979e8/c,12742/c))
for m in(.45,.05,.0086):g=Epp*1e6/m;print('m<%.4f eV gamma %.2e own time for 499+2 s: %.2e s'%(m,g,501.3/g))
print('weak reach hbar/MWc %.2e fm; Z %.2e; proton diameter/that %.0f'%(.19733/80.37,.19733/91.19,2*.841/(.19733/80.37)))
x=.27;R=412*x**(1.265-.0954*np.log(x));print('electron 0.27 MeV range %.0f mg/cm2 = %.2f mm in rock 2.65; .42 MeV %.2f mm'%(R,R/265*1.0/1.0*1.,412*.42**(1.265-.0954*np.log(.42))/265))
print('SK solar per day',65443/2970,'; through tank/s %.1e'%(tot*39.3e2*41.4e2))
# after Earth: chance to touch anything in 1e10 ly of cosmic gas 2.5e-7 H/cm3
print('cosmos: %.1e'%(2.5e-7*1e10*9.46e17*2e-45))
for e in (.27,.6,1.,2.,3.):
    n=NA/207.2*11.34*cevns(e,82,125.2);el_=NA/207.2*11.34*82*float(np.ravel(.55*nue(e,1)+.45*nue(e,0))[0]);print('lead half thickness at %.2f MeV: %.2f ly (electrons only %.0f)'%(e,np.log(2)/(n+el_)/9.4607e17,np.log(2)/el_/9.4607e17))
