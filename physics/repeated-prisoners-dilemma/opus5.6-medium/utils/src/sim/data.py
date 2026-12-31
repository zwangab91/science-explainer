# Collects what the film shows from the simulations into web/data.json
import numpy as np,json
from grid import run
z=np.load('t.npz');M,C,o=z['M'],z['C'],z['o'];W=[(int((M[i]>M[:,i]+1e-9).sum())) for i in range(63)]
assert o[0]==61 and W[61]==0
i71=71-31;print('k71 beats',W[i71],'rank',list(o).index(i71)+1,'mean',M[i71].mean())
best=None
N=61
for s in range(400):
    g=(np.random.default_rng(s).random((N,N))>.03).astype(int);lab=1-g
    # wanted: one side-by-side pair and one lone light 3-6 away, nothing else near; then the field is shifted to put the pair in the middle (edges wrap)
    c=N//2;ok=False
    for (y,x) in np.argwhere(lab):
        q=np.roll(lab,(c-y,c-x),(0,1))
        if q[c,c+1] and q[c-4:c+5,c-5:c+7].sum()==3:
            L=[p for p in np.argwhere(q[c-4:c+5,c-5:c+7])+[c-4,c-5] if tuple(p) not in((c,c),(c,c+1))][0]
            if max(abs(L[0]-c),abs(L[1]-c))>=3 and abs(L[1]-c)>=3 and L[0]>=c:ok=(c,c,L.tolist());g=1-q;break
    if ok:
        r1=run(1,g,2)
        if (r1[2]==0).sum()==0 and r1[1].min()==1:best=(s,ok,g);break
s,ok,g=best;R=run(10,g,40);fr=[round(float((x==0).mean()),4) for x in R];T=next(i for i,x in enumerate(R) if (x==0).all());print('seed',s,ok,'start',int((g==0).sum()),fr,'full at',T)
print(R[1][ok[0]-4:ok[0]+5,ok[1]-4:ok[1]+6])
json.dump(dict(o=[int(x) for x in o],M=np.round(M,3).tolist(),C=np.round(C,3).tolist(),W=W,avg=np.round(M.mean(1),3).tolist(),N=N,pair=ok[:2],lone=ok[2],grid=[''.join(map(str,x.ravel())) for x in R[:T+1]]),open('../web/data.json','w'))
