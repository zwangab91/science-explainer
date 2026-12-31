import json,re
c=json.load(open('web/cues.json'));f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,t*1000%1000);n=1;o=''
for k,(a,b,t) in c.items():
    if k=='END':continue
    w=t.split();m=max(1,-(-len(t)//78));parts=[];cur=''
    for x in w:
        if len(cur)+len(x)>len(t)/m+4 and cur:parts.append(cur);cur=x
        else:cur=(cur+' '+x).strip()
    parts.append(cur);tot=sum(map(len,parts));p=a
    for q in parts:
        e=p+(b-a)*len(q)/tot;o+=f"{n}\n{f(p)} --> {f(e)}\n{q}\n\n";n+=1;p=e
open('out/asymptotic-freedom.srt','w').write(o)
