import json
J=json.load(open('timing.json'))['lines']
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
o=[];n=1
for l in J:
    w=l['text'].split();k=max(1,-(-len(l['text'])//84));c=[];step=-(-len(w)//k)
    parts=[' '.join(w[i:i+step]) for i in range(0,len(w),step)];tot=sum(map(len,parts));t=l['start']
    for p in parts:
        d=(l['end']-l['start'])*len(p)/tot;o.append(f"{n}\n{f(t)} --> {f(t+d)}\n{p}\n");n+=1;t+=d
open('subs.srt','w').write('\n'.join(o))
