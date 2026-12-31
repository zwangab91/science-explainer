import json,re
C=json.load(open('web/cues.json'))['cues'];f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000);n=0;o=''
for s,e,x in C.values():
    x=x.replace('two thousand','2000').replace('a hundred and forty-four','144');p=re.findall(r'[^.?!]+[.?!]+',x);g=[]
    for q in p:
        q=q.strip()
        if g and len(g[-1])+len(q)<84: g[-1]+=' '+q
        else: g.append(q)
    T=sum(map(len,g));t=s
    for q in g: d=(e-s)*len(q)/T;n+=1;o+=f'{n}\n{f(t)} --> {f(t+d)}\n{q}\n\n';t+=d
open('out/f.srt','w').write(o)
