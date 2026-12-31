import sys
import numpy as np
ME=5.972e24;MS=1.989e30;MeMs=ME/MS
# gold per merger, Cote method: solar r residual pattern
au=1.05e-9*.942
for lab,norm,lo,hi in (("low-Ye ejecta .002-.01, A>110 pattern (Cote)",7.08e-8/.284,.002,.01),("low-Ye .03-.05 (Smartt etc.)",7.08e-8/.284,.03,.05),("all ejecta .01-.04, full r pattern",35e-8,.01,.04)):
    f=au/norm;print(lab,"Au frac %.2e"%f,"Earth masses %.1f-%.1f"%(f*lo/MeMs,f*hi/MeMs))
# s-process waiting time, Sr-86 MACS(30keV)~64 mb, Sr-87 ~ 92 mb, Sr-88 ~6 mb
kT=30e3*1.602e-19;mn=1.675e-27;vT=np.sqrt(2*kT/mn)*100
for n in (1e6,1e7,1e8,1e10):
    print("n=%g"%n,[round(1/(n*s*1e-27*vT)/3.156e7,2) for s in (64,92,6)],"yr for Sr86,87,88")
# body
from importlib.machinery import SourceFileLoader
el=SourceFileLoader('el',sys.argv[1]).load_module()
b=dict(O=65,C=18.5,H=9.5,N=3.2,Ca=1.5,P=1.0,K=.4,S=.3,Na=.2,Cl=.2,Mg=.1)
tot=sum(b.values());s=sum(m*el.FR[el.Z[k]] for k,m in b.items())/tot*100
print(dict(zip("BB massive AGB WD fast CR".split(),s.round(1))))
bad=[el.SY[z-1] for z in range(1,119) if el.FR[z].sum() and abs(el.FR[z].sum()-1)>.003];print("bad sums",bad)
# Q values
BE=dict(Fe56=492.260,Co57=498.286,Ni60=526.846,He4=28.296,Te112=941.0,Fe59=511.7,Ni62=545.262)
print("Fe56+p",BE['Co57']-BE['Fe56'],"Fe56+He4",BE['Ni60']-BE['Fe56']-BE['He4'])
print("14 He4 -> Ni56 per nucleon vs; Fe56+13... to heavier from NSE: break 1 Fe56 into 14 He4 costs",492.26-14*28.296)
print("5 of 14.. rearrange 15 Fe56 -> 14 Ni60 :",14*526.846-15*492.26, "(needs 28 p->n changes)")
