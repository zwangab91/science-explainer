import numpy as np
from scipy.integrate import quad
# LCDM scale factor, Planck 2018
H0,Om=67.4,.315;OL=1-Om-9.2e-5;Or=9.2e-5
Gyr=977.8 # 1/H0[km/s/Mpc] in Gyr = 977.8/H0
age=lambda a,H0=H0:977.8/H0*quad(lambda x:1/np.sqrt(Om/x+Or/x**2+OL*x*x),0,a)[0]
print('age',age(1)); from scipy.optimize import brentq
for T in(1,2,3,5): a=brentq(lambda a:age(1)-age(a)-T,.05,.999);b=brentq(lambda a:age(a)-age(1)-T,1,3);print(T,'Gyr ago a=',a,' ahead a=',b)
for h in(67.4,70,73.5):print(h,'%/Gyr',h/977.8*100,' km/s at 100Mly',h*30.66,' 1% takes Myr',.01*977.8/h*1000)
d=np.genfromtxt('cache/pantheon_plus.dat',names=True,dtype=None,encoding=None)
m=(d['zHD']>.01)&(d['zHD']<.1);print('SN',m.sum(),len(set(d['CID'][m])))
D=10**(d['MU_SH0ES'][m]/5-5);z=d['zHD'][m];print('slope',np.median(299792*z/D))
print('all z max',d['zHD'].max())
