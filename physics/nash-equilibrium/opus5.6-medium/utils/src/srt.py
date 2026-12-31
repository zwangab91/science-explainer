import json,re
J=json.load(open('timing.json'));o=[];k=0
f=lambda s:f"{int(s//3600):02}:{int(s%3600//60):02}:{int(s%60):02},{int(s%1*1000):03}"
for c in J['cues']:
    if not c['text']:continue
    w=c['text'].split();L=[];cur=''
    for x in w:
        if len(cur)+len(x)>74 or (len(cur)>28 and cur[-1] in '.?!'):L.append(cur);cur=x
        else:cur=(cur+' '+x).strip()
    L.append(cur);n=sum(map(len,L));s=c['s']
    for l in L:
        e=s+(c['e']-c['s'])*len(l)/n;k+=1;o.append(f"{k}\n{f(s)} --> {f(e)}\n{l}\n");s=e
open('nash.srt','w').write('\n'.join(o));print(k)
