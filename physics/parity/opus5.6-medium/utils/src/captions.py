# Captions from the narration timings: cues.json -> captions.srt
import json,textwrap
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
o=[];n=0
for c in json.load(open('cues.json'))['cues']:
    L=textwrap.wrap(c['text'],42);P=[L[i:i+2] for i in range(0,len(L),2)];t=c['t0']
    for p in P:
        d=(c['t1']-c['t0'])*sum(map(len,p))/sum(map(len,L));n+=1;o.append(f"{n}\n{f(t)} --> {f(t+d)}\n"+'\n'.join(p)+'\n');t+=d
open('captions.srt','w').write('\n'.join(o))
