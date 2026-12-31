# staircase from trapping: a level carries current only once its filled region links up across the chip (percolation)
import numpy as np;from scipy.ndimage import gaussian_filter,label
rg=np.random.default_rng(1);n=360;thr=[]   # 360 cells, hills 6 cells wide (sigma)
for s in range(400):
    v=gaussian_filter(rg.standard_normal((n,n)),4.,mode='reflect');r=np.sort(v.ravel());lo,hi=.2,.8
    for _ in range(11):
        m=(lo+hi)/2;l,_k=label(v<r[int(m*n*n)]);a=set(l[0])&set(l[-1]);a.discard(0)
        if a: hi=m
        else: lo=m
    thr.append((lo+hi)/2)
thr=np.sort(thr);print('link-up filling: mean',np.mean(thr),'sd',np.std(thr))
nu=(np.arange(1150)+1)/250;f=nu%1;np.save('cache/stair.npy',np.floor(nu)+np.searchsorted(thr,f)/len(thr));np.save('cache/stair_nu.npy',nu)
