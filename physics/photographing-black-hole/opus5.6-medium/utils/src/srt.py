import json,re
f=lambda t:f'{int(t//3600):02d}:{int(t//60)%60:02d}:{int(t)%60:02d},{int(t*1000)%1000:03d}'
C=json.load(open('cues.json'))['cues'];o=[];n=1
for i,c in enumerate(C):
    s=c['text'].replace('M eighty-seven','M87').replace('twenty seventeen','2017');P=[]
    for x in re.split(r'(?<=,) ',s):
        if P and len(P[-1])+len(x)<78: P[-1]+=' '+x
        else: P.append(x)
    T=sum(map(len,P));t=c['t0'];end=c['t1']
    for k,x in enumerate(P):
        d=(end-t if k==len(P)-1 else (c['t1']-c['t0'])*len(x)/T);e=t+d
        if k==len(P)-1: e=min(max(e,t+1.0),C[i+1]['t0']-.03 if i+1<len(C) else 1e9)
        if len(x)>44:
            m=min((abs(j-len(x)/2),j) for j,ch in enumerate(x) if ch==' ')[1];x=x[:m]+'\n'+x[m+1:]
        o.append(f'{n}\n{f(t)} --> {f(e)}\n{x}\n');n+=1;t+=d
open('captions.srt','w').write('\n'.join(o));print(n-1,max(len(l) for b in o for l in b.split('\n')))
