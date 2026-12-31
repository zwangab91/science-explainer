import json
f=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{int(round(t%1*1000))%1000:03d}'
n=0;o=''
for c in json.load(open('cues.json'))['cues']:
    w=c['text'].split();k=max(1,-(-len(c['text'])//78));L=-(-len(w)//k);P=[' '.join(w[i:i+L]) for i in range(0,len(w),L)];T=len(c['text']);t=c['t0']
    for p in P: d=(c['t1']-c['t0'])*len(p)/sum(map(len,P));n+=1;o+=f'{n}\n{f(t)} --> {f(t+d)}\n{p}\n\n';t+=d
open('The Hammer and the Feather.srt','w').write(o)
