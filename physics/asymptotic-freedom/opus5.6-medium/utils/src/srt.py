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
ms=lambda m:(lambda v:'%02d:%02d:%02d,%03d'%(v//3600000,v//60000%60,v//1000%60,v%1000))(int(m[1])*3600000+int(m[2])*60000+int(m[3])*1000+int(m[4])+3200)  # the title opening is 3.2 s long
open('out/asymptotic-freedom.srt','w').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d{3})',ms,o))
