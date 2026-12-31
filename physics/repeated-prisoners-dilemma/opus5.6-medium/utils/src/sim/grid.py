# Lattice experiment: every player plays its 8 neighbours, then copies the best scorer among itself and its neighbours.
import numpy as np
def score(n):# per pair totals, tit for tat vs always cheat, n rounds
    return np.array([[3*n,0+(n-1)],[5+(n-1),n]],float)  # rows me: 0 coop(TFT),1 cheat
def step(g,P):
    N=len(g);S=np.zeros((N,N));sh=[(i,j) for i in(-1,0,1) for j in(-1,0,1) if i or j]
    for d in sh:S+=P[g,np.roll(g,d,(0,1))]
    best=S.copy();who=g.copy()
    for d in sh:
        s=np.roll(S,d,(0,1));o=np.roll(g,d,(0,1))
        m=(s>best)|((s==best)&(o==g)&False);best=np.where(m,s,best);who=np.where(m,o,who)
    return who
def run(n,g,T):
    P=score(n);out=[g]
    for _ in range(T):out.append(step(out[-1],P))
    return np.array(out)
if __name__=='__main__':
    for n in(1,2,3,5,10,20):
        r=[]
        for pat in('single','pair','2x2','3x3'):
            g=np.ones((31,31),int);a={'single':(1,1),'pair':(1,2),'2x2':(2,2),'3x3':(3,3)}[pat];g[15:15+a[0],15:15+a[1]]=0
            o=run(n,g,14);r.append((pat,[int((x==0).sum()) for x in o[[1,2,5,14]]]))
        print(n,r)
    for p in(.02,.03,.05,.5):
        g=(np.random.default_rng(3).random((61,61))>p).astype(int)
        for n in(1,10):print(p,n,[round(float((x==0).mean()),3) for x in run(n,g,40)[[0,1,2,4,8,12,16,24,40]]])
