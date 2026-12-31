import numpy as np
# swing: 25 kg rider, L=2.4 m, 5% amplitude loss per swing (assumed), 8 N for 0.8 s once per swing (same solver as the film)
import film as F
L=2.4;g=9.81
print('period, small swings',F.T0)
def amp(a,per=F.T0):   # largest reach in each swing, metres
    k=int(per*24);x=abs(a[:,0])*L;return [x[i*k:(i+1)*k].max() for i in range(len(x)//k)]
A=amp(F.swing(260,'r'));print('regular pushes: after 1,2,5,10,20,40,75:',[round(A[n-1],3) for n in(1,2,5,10,20,40,75)])
for r in(.6,.72,.8,.9,1.1,1.3,2.):print('one push every',r,'periods: largest reach',round(float(abs(F.swing(240,'w',period=F.T0*r)[:,0]).max()*L),3),'m')
# glass
f=630;W=2*np.pi*f
for Q in(3000,3500,4000):
    a=2e-3;print('Q',Q,'static um',a/Q*1e6,'per push um',np.pi*a/Q*1e6,'N=Q/pi',Q/np.pi,'tau',2*Q/W,'99% t',4.6*2*Q/W,'1% off',1/np.hypot(1-1.01**2,1.01/Q)/Q, 1/(1/np.hypot(1-1.01**2,1.01/Q)/Q),'semitone',Q*abs(1-1.0595**2))
for Q in(1800,2500,3500):F_=2*.1/(2e-3*Q);print('0.1 J at 2 mm each way, Q',Q,': peak push',round(F_,4),'N = weight of',round(F_/9.81*1e3,1),'g')
for dB in(105,120,125):print(dB,2e-5*10**(dB/20)*2**.5,'Pa peak')
