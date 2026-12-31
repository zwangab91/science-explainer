# Captions from the narration timings: python srt.py  Writes muons.srt
import json
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t%1*1000)
n=1;o=''
for c in json.load(open('cues.json'))['cues']:
    w=c['text'].split();k=max(1,-(-len(c['text'])//84));m=-(-len(w)//k);p=[' '.join(w[j:j+m]) for j in range(0,len(w),m)];T=sum(map(len,p));t=c['t0']
    for x in p:d=(c['t1']-c['t0'])*len(x)/T;o+=f'{n}\n{f(t)} --> {f(t+d)}\n{x}\n\n';n+=1;t+=d
open('muons.srt','w').write(o)
