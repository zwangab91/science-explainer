# Every number shown or spoken in "Quantum Computing", by direct state-vector simulation (no formulas borrowed)
import numpy as np, json
from math import gcd,pi,sqrt,asin,sin
H=np.array([[1,1],[1,-1]])/sqrt(2)
print('coin: one flip P',(H@[1,0])**2,' two flips P',np.round((H@H@[1,0])**2,12),' looked in between',(H**2)@(H**2)@[1,0])
print('paths to tails:',H[1,0]*H[0,0],H[1,1]*H[1,0],' to heads:',H[0,0]*H[0,0],H[0,1]*H[1,0])
def grover(n,w,K):
    # gates on n qubits: H on each, oracle sign flip, then H..H, flip all but |0>, H..H
    N=2**n;s=np.zeros(N);s[0]=1
    def had(v):
        v=v.reshape([2]*n)
        for q in range(n):v=np.moveaxis(np.tensordot(H,v,axes=(1,q)),0,q)
        return v.reshape(N)
    s=had(s);out=[s.copy()]
    for k in range(K):
        s=s.copy();s[w]*=-1;s=had(s);s[1:]*=-1;s=had(s);out.append(s.copy())
    return np.array(out)
W=0b101101;g=grover(6,W,14)
o=[i for i in range(64) if i!=W]
print('N=64 rounds: P(right)');[print(k,round(g[k,W]**2,5),'amp right',round(g[k,W],4),'wrong',round(g[k,o[0]],4),'spread',np.ptp(g[k,o]).round(12)) for k in range(14)]
print('growth in round 1:',g[1,W]/g[0,W]);print('classical mean tries N=64:',np.mean(np.arange(1,65)))
g20=None;N=10**6;a=np.array([1/sqrt(N),1/sqrt(N)]) # right, each wrong (exact two-value recursion)
best=(0,0);P=[]
for k in range(1,1000):
    r,w=-a[0],a[1];m=(r+(N-1)*w)/N;a=np.array([2*m-r,2*m-w]);P.append(a[0]**2)
print('N=1e6 best round',int(np.argmax(P))+1,max(P),' first >0.99:',next(i for i,p in enumerate(P) if p>.99)+1,' classical mean',(N+1)/2)
# Shor N=21, a=2, Q=128
M,b,Q=21,2,128;f=np.array([pow(b,x,M) for x in range(Q)]);print('2^x mod 21:',f[:14]);r=next(i for i in range(1,30) if f[i]==1);print('period',r,'gcds',gcd(b**(r//2)-1,M),gcd(b**(r//2)+1,M))
pr=np.zeros(Q)
for v in set(f):pr+=np.abs(np.fft.fft((f==v)/sqrt(Q))/sqrt(Q))**2
print('sum',pr.sum(),'peaks',[(int(i),round(float(pr[i]),3)) for i in np.argsort(-pr)[:10]]);
near=sum(pr[int(round(j*Q/r))+d] for j in range(6) for d in(-1,0,1) if 0<=int(round(j*Q/r))+d<Q);print('prob within 1 of a spike',near)
print('Willow: d=7 0.143%/cycle, factor 2.14 -> d5',.143*2.14,'d3 (same factor)',.143*2.14**2)
print('steps: Gidney 2025 6.5e9 Toffoli vs ~1e3 steps per slip')
json.dump(dict(W=W,grover=g.tolist(),shor=pr.tolist()),open('web/phys.json','w'))
