import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def mk(h,Om,Or=9.2e-5):
    H=h/977.792;E=lambda a:np.sqrt(Om/a**3+Or/a**4+1-Om-Or)
    age=lambda a:quad(lambda x:1/(x*H*E(x)),0,a,limit=400,points=None)[0]
    return H,E,age
for h in(67.4,73.5):
    H,E,age=mk(h,.315);t0=age(1);a1=brentq(lambda a:age(a)-t0-1,1,1.3)
    print(h,'t0 %.2f'%t0,'a(+1Gyr) %.4f'%a1)
H,E,age=mk(67.4,.315);t0=age(1)
for T in(2.4,.024,.008,3.7e-4):
    a=brentq(lambda a:age(a)-T,1e-5,1);print('age',T,'a %.5f'%a,'T_cmb %.0f K'%(2.7255/a))
for z in(.02,.05,.1):print(z,'%.0f Mly'%(quad(lambda x:299792.458/(67.4*E(1/(1+x))),0,z)[0]*3.26156))
print('73: 400 Mly ->',400/3.26156*73)
d=open(sys.argv[1]).read().split('\n');hd=d[0].split();R=[l.split() for l in d[1:] if l.strip()]
c={k:i for i,k in enumerate(hd)};print(hd[:20],len(R))
z=np.array([float(r[c['zHD']]) for r in R]);mu=np.array([float(r[c['MU_SH0ES']]) for r in R]);cid=np.array([r[c['CID']] for r in R])
D=10**(mu/5-5)/(1+z);k=(z>.01)&(D*3.26156<1000);print('rows',k.sum(),'unique SN',len(set(cid[k])),'slope cz/Dc median %.1f'%np.median(299792.458*z[k]/D[k]),'vs lum dist %.1f'%np.median(299792.458*z[k]/D[k]/(1+z[k])))
x=D[k]*3.26156;v=299792.458*z[k]
for q in(200,400,800):
    m=abs(x/q-1)<.06;print(q,m.sum(),'median v %.0f, scatter %.0f%%'%(np.median(v[m]/x[m])*q,100*np.std(v[m]/x[m])/np.mean(v[m]/x[m])))
