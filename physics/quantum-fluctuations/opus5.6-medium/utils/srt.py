import json,re
from script import L
T=json.load(open('timing.json'));n=1;o=''
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for i,g,x in L:
    a,b=T[i];ps=[p for p in re.split(r'(?<=[.?!])\s+',x)];q=[]
    for p in ps:
        w=p.split()
        while len(' '.join(w))>84:
            k=len(w)//2;c=[j for j in range(1,len(w)) if w[j-1].endswith((',',':')) and 12<len(' '.join(w[:j]))<=84]
            k=min(c,key=lambda j:abs(j-k)) if c else k;q.append(' '.join(w[:k]));w=w[k:]
        if q and len(q[-1])+len(' '.join(w))<44:q[-1]+=' '+' '.join(w)
        else:q.append(' '.join(w))
    tot=sum(map(len,q));s=a
    for p in q:
        e=s+(b-a)*len(p)/tot;o+=f'{n}\n{f(s)} --> {f(min(e,b))}\n{p}\n\n';n+=1;s=e
open('subs.srt','w').write(o);print(o[-500:])
