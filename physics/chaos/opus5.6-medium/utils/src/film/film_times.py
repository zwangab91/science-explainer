"""moments the sound needs, from the same functions as the picture"""
import numpy as np,json
from dp import run,L1,L2,tip
_C=json.load(open('cues.json'));C={(c['id'],c['i']):(c['t0'],c['t1']) for c in _C['cues']};DUR=_C['dur']
q=lambda id,i=0,e=0:C[(id,i)][e]
A=run(2.1,2.1,T=32,sub=120);B=run(2.1,2.1,7e-5/L1,T=32,sub=120)
def sp(S,T0,T1):
    n=int((T1-T0)*240);n=min(n,len(S)-1);v=np.linalg.norm(np.diff(tip(S[:n+1]),axis=0),axis=1)*240;return T0+np.arange(n)/240,v
REL=q('a3')-.25;opA=sp(A,REL,q('b1')-.05);opB=sp(B,REL,q('b1')-.05);same=sp(A,q('c1',2)+.15,q('c2')-.12)
r2=q('j2',0,1)-3.9;enA=sp(A,r2,DUR);enB=sp(B,r2,DUR)
gp=lambda g:np.argmax(np.linalg.norm(tip(A)-tip(run(2.1,2.1,g/L1,T=32,sub=120)),axis=1)>.1)/240
panes=[(q(k,0 if i else 2)+(-.45 if i==3 else .05 if i else 0),gp(g),k) for i,(k,g) in enumerate((('d1',7e-5),('d2',7e-8),('d3',1e-10),('d4',1.7e-15)))]
crowd=q('h2',1)+1.1
per=1.51;beats=[q('c4',1)-.7+(k+.0)*per/3.2 for k in range(11)]
