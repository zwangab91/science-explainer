import json,re,sys
C=json.load(open('cues.json'))['cues'];f=lambda t:f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}';o=[]
for c in C:
    w=c['text'].split();n=max(1,-(-len(c['text'])//84));L=sum(map(len,w))+len(w);parts=[[]];acc=0
    for x in w:
        if acc>=L/n*len(parts) and len(parts)<n: parts.append([])
        parts[-1].append(x);acc+=len(x)+1
    t=c['t0'];d=c['t1']-c['t0']
    for p in parts:
        s=' '.join(p);e=t+d*(len(s)+1)/L
        if len(s)>42:
            m=min((i for i,ch in enumerate(s) if ch==' '),key=lambda i:abs(i-len(s)/2));s=s[:m]+'\n'+s[m+1:]
        o.append((t,min(e+.15,c['t1']+.25) if p is parts[-1] else e,s));t=e
open(sys.argv[1],'w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{s}\n' for i,(a,b,s) in enumerate(o)))
