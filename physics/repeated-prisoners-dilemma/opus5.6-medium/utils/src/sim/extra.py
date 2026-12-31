# noise: a move flips by mistake with chance e. TFT pair vs forgiving pair (forgives 1 cheat in 3)
import numpy as np
P=np.array([[3,0],[5,1]]);
def pair(q,e,n=400000,s=1):
    R=np.random.default_rng(s);u=R.random((n,4));a=b=0;t=np.zeros(2);cc=0
    for x in u:
        na=1 if a_b[0] and x[0]>=q else 0
        nb=1 if a_b[1] and x[1]>=q else 0
        na^=x[2]<e;nb^=x[3]<e;t+=P[na,nb],P[nb,na];cc+=(na==0 and nb==0);a_b[0],a_b[1]=nb,na
    return t.mean()/n,cc/n
for q in(0,1/3):
    for e in(.01,):
        a_b=[0,0];print('forgive',round(q,2),'error',e,pair(q,e))
# rounds a cheat costs: threshold for w
w=np.linspace(0,.99,9901);v=3/(1-w);alld=5+w/(1-w);alt=5/(1-w*w);print('need w >=',w[(v>=alld)&(v>=alt)][0], 'alld only',w[v>=alld][0])
