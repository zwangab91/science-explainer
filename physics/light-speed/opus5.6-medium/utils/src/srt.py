import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,re
c=json.load(open(ROOT+'/out/cues.json'))['cues'];n=0;o=''
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for q in c:
    parts=[]
    for s in re.split(r'(?<=[.?!])\s+',q['text']):
        if parts and len(parts[-1])+len(s)<80:parts[-1]+=' '+s
        else:parts.append(s)
    L=sum(map(len,parts));t=q['start']
    for p in parts:
        d=(q['end']-q['start'])*len(p)/L;n+=1;o+=f"{n}\n{f(t)} --> {f(t+d+.15)}\n{p}\n\n";t+=d
open(ROOT+'/out/film.srt','w').write(o)
