# Captions from cues.json: python3 src/srt.py out.srt
import json,re,sys
C=json.load(open('cues.json'))['cues'];f=lambda t:'%02d:%02d:%06.3f'%(t//3600,t%3600//60,t%60);o=[]
for c in C:
    w=c['text'].split();n=max(1,round(len(c['text'])/75+.35)) if len(c['text'])>84 else 1;L=len(w);d=c['t1']-c['t0'];pos=0;tot=len(c['text'])
    for i in range(n):
        p=' '.join(w[i*L//n:(i+1)*L//n]);a=c['t0']+d*pos/tot;pos+=len(p)+1;o.append((a,c['t0']+d*min(1,pos/tot),p))
s='\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n" for i,(a,b,p) in enumerate(o))
open(sys.argv[1],'w').write(re.sub(r'(\d\d:\d\d:\d\d)\.(\d{3})',r'\1,\2',s))
