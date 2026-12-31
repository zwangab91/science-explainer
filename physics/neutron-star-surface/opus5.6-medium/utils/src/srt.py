import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import re
from tl import *
f=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{int(t*1000)%1000:03d}'
o=[];n=1
for k,s in sorted(S.items(),key=lambda x:x[1]):
    w=re.split(r'(?<=[.?,]) ',text[k]);c=[]
    for x in w:
        if c and len(c[-1])+len(x)<70:c[-1]+=' '+x
        else:c.append(x)
    T=sum(map(len,c));t=s
    for x in c:
        d=dur[k]*len(x)/T;o.append(f'{n}\n{f(t)} --> {f(t+d)}\n{x}\n');n+=1;t+=d
open(R0+'standing-on-a-neutron-star.srt','w').write('\n'.join(o).replace('T N T','TNT'))
