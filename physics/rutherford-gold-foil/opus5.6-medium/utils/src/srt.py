import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # run from the package folder
import json,re
L=json.load(open('src/timeline.json'))['lines'];o=[];n=1
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for l in L:
    s=re.split(r'(?<=[.?!])\s+',l['text']);c=[]
    for x in s:
        w=x.split()
        k=-(-len(x)//80)
        for i in range(k):c.append(' '.join(w[i*len(w)//k:(i+1)*len(w)//k]))
    tot=sum(map(len,c));t=l['t0'];d=l['t1']-l['t0']
    for x in c:
        e=t+d*len(x)/tot;o.append(f"{n}\n{f(t)} --> {f(e)}\n{x}\n");n+=1;t=e
open('work/captions.srt','w').write('\n'.join(o))
