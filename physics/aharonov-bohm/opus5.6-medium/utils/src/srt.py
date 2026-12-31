import json,textwrap
C=json.load(open('cues.json'))['cues'];o=[];f=lambda x:(lambda m:f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}")(int(round(x*1000)))
for i,c in enumerate(C):
    t=c['text'];P=[t] if len(t)<=84 else textwrap.wrap(t,len(t)//2+8);L=sum(map(len,P));x=c['t0']
    for k,p in enumerate(P):
        y=x+(c['t1']-c['t0'])*len(p)/L;e=y if k<len(P)-1 else min(y+.3,C[i+1]['t0']-.02 if i+1<len(C) else y+.3)
        o.append(f"{len(o)+1}\n{f(x)} --> {f(e)}\n"+"\n".join([p] if len(p)<=48 else textwrap.wrap(p,len(p)//2+7)));x=y
open('film.srt','w').write("\n\n".join(o)+"\n");print(len(o))
