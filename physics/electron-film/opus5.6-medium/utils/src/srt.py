# Captions from the narration text and the line times: out/electron.srt (assemble.py moves them 3 s later, behind the title)
from script import L;import json,textwrap,re
q=json.load(open('vo/cues.json'))['cues'];o=[];n=0
def f(t): ms=round(t*1000); return '%02d:%02d:%02d,%03d'%(ms//3600000,ms//60000%60,ms//1000%60,ms%1000)
for i,x,_ in L:
    a,b=q[i];ps=[]
    for s in re.split(r'(?<=[.?]) ',x):
        if ps and len(ps[-1])+len(s)<70: ps[-1]+=' '+s
        else: ps+=textwrap.wrap(s,80)
    tot=sum(map(len,ps));t=a
    for k,p in enumerate(ps):
        d=(b-a)*len(p)/tot;n+=1;o.append(f"{n}\n{f(t)} --> {f(t+d if k<len(ps)-1 else b+.2)}\n"+'\n'.join(textwrap.wrap(p,42))+'\n');t+=d
open('out/electron.srt','w').write('\n'.join(o))
