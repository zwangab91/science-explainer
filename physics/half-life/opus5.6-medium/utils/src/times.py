# exports the exact decay moments seen on screen, for the sound
import film as F,numpy as np
from film import *
o={}
dt=np.random.default_rng(2).exponential(3.2,230)+q('a3')+.4;o['open_']=dt[dt<q('a3',1,1)+.5][::2]
a=q('a3',1,1)+.6;d=np.random.default_rng(5).exponential(5.5,len(TP_));o['title']=(a+d[d<3.2])[::3]
c=[]
for x in DS:
    if x<T:c.append(c1+x/YR)
    elif x<3*T:
        z=S2+(x-T)/YR
        if z<S3:c.append(z)
o['crowd']=np.array(c)[::2]
tg=q('c4',4)+.55;tg2=q('c4',5)+2.;o['coin']=[tg+.05*i if C1_[i]=='T' else tg2+.05*i for i in range(8) if C1_[i]=='T' or C2_[i]=='T'];o['C1']=C1_
for n,k,nm in((10,0,'run10'),(100,1,'run100')):
    _,_,r0,r1=DR[k];d=np.concatenate(D3[n]);o[nm]=r0+d[d<3*T]/(3*T)*(r1-r0)
o['r3']=DR[2][2:]
# The ticks of the tree scene were set before one more random draw was added to film.py, so they use the tree's earlier list of decay times
import film as FM
_R0=np.random.default_rng(21);_R0.choice(len(FM._s),620,p=FM._w/FM._w.sum());_R0.uniform(size=1240);W0=_R0.exponential(T/LN2,620);o['tree']=(t0Y+W0[W0<2*T]/TRt)[::4]
n=70;z0,z1=q('e5',1)-.1+.5,q('e5',3)+.5;o['cave']=[z0+T*np.log2(n/(n-j-.5))/35000*(z1-z0) for j in range(69) if T*np.log2(n/(n-j-.5))<35000]
b=q('f3')-.2;u=q('f1',3)-.15+.6+UT;o['uran']=u[u<b-.1]
s0=q('g1',1)+1.0;ts=np.interp(EDY2,[0,1.1,2.4,5.,16.],[s0,q('g2'),q('g2',1),q('g2',1,1),q('g2',1,1)+1.6]);ts=np.sort(ts[EDY2<16]);o['end_']=np.concatenate([ts[:-60:22],ts[-60:]]);o['last']=q('g2',1,1)+3.35
open('film_times.py','w').write('import numpy as np\n'+''.join(f'{k}={np.round(np.array(v),4).tolist() if not isinstance(v,(str,float)) else repr(v)}\n' for k,v in o.items()));print({k:len(v) if hasattr(v,'__len__') else v for k,v in o.items()})
