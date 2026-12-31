from tl import *;import re
o=[];n=0;f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
for l in TL['lines']:
    q=re.split(r'(?<=[.?])\s+',l['text']);b=l['v']+[l['end']]
    i=0
    while i<len(q):
        j=i+1
        while j<len(q) and len(' '.join(q[i:j+1]))<=76:j+=1
        n+=1;o.append(f"{n}\n{f(b[i])} --> {f(b[j]-(.05 if j<len(q) else -.2))}\n{' '.join(q[i:j])}\n");i=j
open('out/film.srt','w').write('\n'.join(o));print(n)
