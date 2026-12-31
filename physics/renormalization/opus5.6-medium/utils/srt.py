import json
C=json.load(open('cues.json'))['cues'];f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
o=[];
for c in C:
    w=c['text'].split();n=max(1,-(-len(c['text'])//78));k=-(-len(w)//n);L=len(c['text']);p=0
    for i in range(0,len(w),k):
        s=' '.join(w[i:i+k]);a=c['t0']+(c['t1']-c['t0'])*p/L;p+=len(s)+1;b=c['t0']+(c['t1']-c['t0'])*min(1,p/L);o.append((a,b+.15 if i+k>=len(w) else b,s))
open('out/Renormalization.srt','w').write('\n'.join(f'{i+1}\n{f(a)} --> {f(b)}\n{s}\n' for i,(a,b,s) in enumerate(o)))
