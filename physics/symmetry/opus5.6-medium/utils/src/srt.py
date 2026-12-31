import json,re
C=json.load(open('src/cues.json'));o=[];n=1
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for i,c in C.items():
    if i=='END':continue
    parts=[]
    for s in re.split(r'(?<=[.?])\s',c['text']):
        while len(s)>84:
            k=[m.end() for m in re.finditer(', ',s)] or [m.end() for m in re.finditer(' ',s)];j=min(k,key=lambda x:abs(x-len(s)/2));parts.append(s[:j].strip());s=s[j:]
        if parts and len(parts[-1])+len(s)<70 and len(s)<40:parts[-1]+=' '+s
        else:parts.append(s)
    L=sum(map(len,parts));t=c['s']
    for p in parts:
        d=(c['e']-c['s'])*len(p)/L;w=p
        if len(p)>44:
            j=min([m.start() for m in re.finditer(' ',p)],key=lambda x:abs(x-len(p)/2));w=p[:j]+'\n'+p[j+1:]
        o.append(f'{n}\n{f(t)} --> {f(t+d)}\n{w}\n');n+=1;t+=d
open('out/symmetry.srt','w').write('\n'.join(o))
