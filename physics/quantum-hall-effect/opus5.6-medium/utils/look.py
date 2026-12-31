import numpy as np,glob,json
import matplotlib; matplotlib.use('Agg');import matplotlib.pyplot as plt
fs=sorted(glob.glob('cache/kubo2_*.npy'));R=np.concatenate([np.load(f) for f in fs]);print(R.shape);nu=(np.arange(R.shape[2])+1)/108
for e in range(3):plt.plot(nu,R.mean(0)[e]);
plt.plot(nu,np.median(R,0)[0],'k--');plt.ylim(0,5.3);plt.grid();plt.savefig('k.png')
m=R.mean(0)[0]
print([(n,[round(float(m[int((n+d)*108)-1]),3) for d in(-.2,-.1,-.03,0,.03,.1,.2)]) for n in(1,2,3,4)])
