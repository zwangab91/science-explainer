# Captions from the narration text and timings
import root,json,re
T=[dict(t0=a,t1=b,text=x) for a,b,x in json.load(open('vo/cues.json'))['cues'].values()]
C=[]
for e in T:
    P=[p for p in re.split(r'(?<=[.?!])\s+',e['text'])]; Q=[]
    for p in P:
        if len(p)>84:
            c=[m.end() for m in re.finditer(r', ',p)]; k=min(c,key=lambda x:abs(x-len(p)/2)) if c else p.rfind(' ',0,len(p)//2+8)+1; Q+=[p[:k].strip(),p[k:].strip()]
        else: Q.append(p)
    # merge very short pieces
    R=[]
    for p in Q:
        if R and len(R[-1])+len(p)<44: R[-1]+=' '+p
        else: R.append(p)
    n=sum(len(p)+6 for p in R); t=e['t0']
    for p in R: d=(e['t1']-e['t0'])*(len(p)+6)/n; C.append([t,t+d,p]); t+=d
for i,c in enumerate(C): c[1]=min(max(c[1]+.25,c[0]+.9),C[i+1][0]-.02 if i+1<len(C) else 1e9)
f=lambda t:f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t%1*1000):03d}'
def wrap(p):
    if len(p)<=42: return p
    k=min([m.start() for m in re.finditer(' ',p)],key=lambda x:abs(x-len(p)/2)); return p[:k]+'\n'+p[k+1:]
open('the-double-slit.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{wrap(p)}\n' for i,(a,b,p) in enumerate(C)))
