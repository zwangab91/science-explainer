import json,re
f=lambda t:f"{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}"
o=[]
for k,(a,b,s) in json.load(open('../web/cues.json')).items():
    if not s: continue
    w=s.split();n=-(-len(s)//80);parts=[];cur=''
    lim=len(s)/n
    for x in w:
        if cur and len(cur)+len(x)/2>lim and len(parts)<n-1: parts.append(cur);cur=x
        else: cur=(cur+' '+x).strip()
    parts.append(cur);t=a
    for p in parts:
        e=t+(b-a)*len(p)/sum(map(len,parts));o.append((t,min(e,b)+(0.15 if p is parts[-1] else 0),p));t=e
open('../../work/captions.srt','w').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n" for i,(a,b,p) in enumerate(o)))
