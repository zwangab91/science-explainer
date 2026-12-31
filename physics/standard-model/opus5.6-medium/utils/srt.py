import json,re
C=json.load(open('cues.json'))['cues'];o=[]
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000)
for c in C:
    w=c['text'].split();n=max(1,-(-len(c['text'])//84));k=-(-len(w)//n);P=[' '.join(w[i:i+k]) for i in range(0,len(w),k)];L=sum(map(len,P));t=c['t0']
    for p in P: d=(c['t1']-c['t0'])*len(p)/L;o.append((t,t+d,p));t+=d
open('film.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{p}\n' for i,(a,b,p) in enumerate(o)))
print(len(o))
