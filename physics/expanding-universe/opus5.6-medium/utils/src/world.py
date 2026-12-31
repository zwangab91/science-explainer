import numpy as np
X=np.load('sim/nb_x.npy',mmap_mode='r');Dn=np.load('sim/nb_d.npy',mmap_mode='r')
ed=np.geomspace(.03,1,101);sv=ed[sorted(set(np.linspace(0,100,41).round().astype(int)))]
rg=np.random.default_rng(4);d1=Dn[-1].astype('f4');c=np.where(d1>1.0)[0];rg.shuffle(c);x1=X[-1][c].astype('f4')/65535
sel=[];occ=set()
for p,i in zip(x1,c):
    k=tuple((p*21).astype(int))
    if k in occ: continue
    occ.add(k);sel.append(i)
    if len(sel)>=2600:break
sel=np.array(sel);P=np.stack([X[j][sel].astype('f8')/65535 for j in range(41)])
for j in range(39,-1,-1): d=P[j]-P[j+1];P[j]=P[j+1]+d-np.round(d)
np.savez('cache/world.npz',P=P.astype('f4'),sv=sv);print(P.shape,abs(P[0]-P[-1]).max()*148,'Mpc max drift')
