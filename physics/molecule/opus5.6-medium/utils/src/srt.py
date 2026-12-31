import sys,json,re; sys.path.insert(0,'src'); from script import LINES
C={c[0]:c[1:] for c in json.load(open('audio/cues.json'))['cues']}; n=0; f=lambda t:f"{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}"; o=[]
for id,tx,_ in LINES:
    a,b=C[id]; p=re.split(r'(?<=[.?!])\s+',tx); g=[]
    for s in p:
        if g and len(g[-1])+len(s)<78: g[-1]+=' '+s
        else: g.append(s)
    L=sum(map(len,g)); t=a
    for s in g: d=(b-a)*len(s)/L; n+=1; o.append(f"{n}\n{f(t)} --> {f(t+d)}\n{s}\n"); t+=d
open('out/molecule.srt','w').write('\n'.join(o))
