import numpy as np
GF=1.1663787e-5; hc2=0.3893794e-27 # GeV^-2 -> cm2
sw=0.2312; NA=6.02214e23; me=0.51099895e-3
flux=dict(pp=(5.98e10,None),Be7=(4.93e9,0.8618),pep=(1.44e8,1.442),B8=(5.46e6,None),N13=(2.78e8,None),O15=(2.05e8,None))
def beta(Q): 
    E=np.linspace(1e-4,Q-1e-6,1500); T=Q-E
    s=E**2*(T+.511)*np.sqrt(np.maximum((T+.511)**2-.511**2,0)); return E,s/np.trapezoid(s,E)
def sig_e(E,L=True): # E MeV
    E=E*1e-3; gL=sw+(0.5 if L else -0.5); gR=sw
    Tm=2*E*E/(me+2*E)
    f=lambda T: gL**2*T - gR**2*E/3*((1-T/E)**3-1) - gL*gR*me*T*T/(2*E*E)
    return 2*GF**2*me/np.pi*f(Tm)*hc2
def sig_ne(E,Pee): return Pee*sig_e(E)+(1-Pee)*sig_e(E,False)
def sig_coh(E,Z,N): # tree-level no form factor
    QW=N-(1-4*sw)*Z; return GF**2*QW**2*(E*1e-3)**2/(4*np.pi)*hc2
srcs=[]
for k,(F,E0) in flux.items():
    if E0: srcs.append((k,F,np.array([E0]),np.array([1.])))
    else:
        Q={'pp':.4203,'B8':14.5,'N13':1.198,'O15':1.732}[k]
        E,s=beta(Q); w=s*np.gradient(E); srcs.append((k,F,E,w/w.sum()))
Ftot=sum(f[1] for f in srcs); print('total flux %.3e'%Ftot, 'mean E pp %.3f'%np.sum(srcs[0][2]*srcs[0][3]))
Pe={'pp':.55,'Be7':.53,'pep':.5,'B8':.33,'N13':.53,'O15':.52}
def rate(comp,ne): # comp list (Z,N,n per g) ; ne per g -> /g/s for e and N
    re=rn=0
    for k,F,E,w in srcs:
        re+=F*ne*np.sum(w*np.array([sig_ne(x,Pe[k]) for x in E]))
        for Z,N,n in comp: rn+=F*n*np.sum(w*sig_coh(E,Z,N))
    return re,rn
# body per gram: O65 C18.5 H9.5 N3.2 Ca1.5 P1
b=[(8,8,.65,16),(6,6,.185,12),(1,0,.095,1),(7,7,.032,14),(20,20,.015,40),(15,16,.01,31)]
comp=[(Z,N,f*NA/A) for Z,N,f,A in b]; ne=sum(Z*f*NA/A for Z,N,f,A in b)
r=rate(comp,ne); print('body 70kg per week e, nuc',r[0]*7e4*604800,r[1]*7e4*604800,'recoil includes all energies')
# earth: column 2*integral rho dr PREM ~ 1.1e10 g/cm2 ; composition by mass Fe .32 O .30 Si .15 Mg .14 S .03 Ni .018 Ca .015 Al .014
b=[(26,30,.32,56),(8,8,.30,16),(14,14,.15,28),(12,12,.139,24),(16,16,.03,32),(28,31,.018,59),(20,20,.015,40),(13,14,.014,27)]
# central path has much more Fe: compute core vs mantle
core=[(26,30,.88,56),(28,31,.05,59),(14,14,.05,28)]; mant=[(8,8,.44,16),(12,12,.228,24),(14,14,.21,28),(26,30,.063,56),(20,20,.025,40),(13,14,.024,27)]
def col():
    # PREM-ish layers r km, mean dens
    L=[(0,1221,12.9),(1221,3480,10.9),(3480,5701,4.9),(5701,6346,3.7),(6346,6371,2.8)]
    return 2*sum((b-a)*1e5*d for a,b,d in L[:2]),2*sum((b-a)*1e5*d for a,b,d in L[2:])
cc,cm=col(); print('column g/cm2 core,mantle %.3e %.3e'%(cc,cm))
tot=np.zeros(2)
for cp,C in ((core,cc),(mant,cm)):
    comp=[(Z,N,f*NA/A) for Z,N,f,A in cp]; ne=sum(Z*f*NA/A for Z,N,f,A in cp)
    tot+=np.array(rate(comp,ne))*C/Ftot
print('P nudged e, nuc, per 60e9:',tot*6e10,tot.sum()*6e10)
comp=[(82,125,NA/207.2)]; ne=82*NA/207.2
r=np.array(rate(comp,ne))/Ftot*11.34
print('lead half thickness ly',np.log(2)/r.sum()/9.4607e17,'mean free path ly',1/r.sum()/9.4607e17,'e only half',np.log(2)/r[0]/9.4607e17)
# pp only typical
# proper time
m=.45;print('proper time ms KATRIN .45 eV, .27 MeV',499.0*m/.27e6*1e3,'0.0425?',2*6371e3/2.998e8)
print('W range fm',197.327/80369.2,'ratio to proton diameter',2*.8409/(197.327/80369.2))
print('thumb: cm2 for 60e9 at',Ftot,6e10/Ftot)
print('SK per day',65443/2970)
print('body: 0.17 m2*..',Ftot*.5e4)
ne100=3.307e31/1e8
print('Borexino pp cpd/100t', 5.98e10*3.307e31*np.sum(srcs[0][3]*np.array([sig_ne(x,.55) for x in srcs[0][2]]))*86400)
S=srcs[0]; 
def half(E,Pe): 
    s=82*sig_ne(E,Pe)+sig_coh(E,82,125.2); return np.log(2)/(s*NA/207.2*11.34)/9.4607e17
print('lead half ly at .27, .3, .42, .862 MeV',[round(half(x,.55),2) for x in (.27,.3,.42,.862)])
s=np.sum(S[3]*np.array([82*sig_ne(x,.55)+sig_coh(x,82,125.2) for x in S[2]])); print('pp averaged',np.log(2)/(s*NA/207.2*11.34)/9.4607e17)
