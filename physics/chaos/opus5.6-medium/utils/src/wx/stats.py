# growth of the difference between the two runs, and comparison with the largest it can be
import numpy as np
a=np.load('a.npy',mmap_mode='r');b=np.load('b.npy',mmap_mode='r');n=min(len(a),len(b))
LAT=np.degrees(np.arcsin(np.polynomial.legendre.leggauss(64)[0]));w=np.cos(np.radians(LAT));nh=(LAT>30)&(LAT<70)
r=lambda d:np.sqrt((d[:,nh]**2*w[nh]).mean()/w[nh].mean())
sat=np.mean([r(a[i,4]-a[j,4]) for i,j in((0,120),(16,160),(40,180),(80,199))])
for i in range(0,n,8):
    d=b[i]-a[i];an=lambda x:x[4][:,nh]-np.asarray(a[:,4]).mean(0)[:,nh]
    print(i//8,'z500 NH rms %.1f m (%.0f%% of two unrelated days)'%(r(d[4]),100*r(d[4])/sat),'T850 %.2f'%r(d[2]),'anomaly corr %.2f'%np.corrcoef(an(a[i]).ravel(),an(b[i]).ravel())[0,1])
