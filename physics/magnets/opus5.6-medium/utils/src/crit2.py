from sims import *
s=np.load('sim/crit.npy').ravel();t0=time.time()
for k in range(40):
    sw(s,(2880,5120,1),1-np.exp(-2/TC),6,100+k);m=s.mean();print(k,m,round(time.time()-t0),flush=True)
    if abs(m)<.10 and k>5:break
np.save('sim/crit_b.npy',s.reshape(2880,5120));print('done')
