import json
C=json.load(open('cues.json'))['cues'];o=[];n=0
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for c in C:
    w=c['text'].split();k=max(1,-(-len(c['text'])//78));m=-(-len(w)//k);P=[' '.join(w[i:i+m]) for i in range(0,len(w),m)];L=sum(map(len,P));t=c['t0']
    for p in P: d=(c['t1']-c['t0'])*len(p)/L;n+=1;o.append(f"{n}\n{f(t)} --> {f(t+d+(.12 if p is P[-1] else 0))}\n{p}\n");t+=d
open('film.srt','w').write('\n'.join(o))
