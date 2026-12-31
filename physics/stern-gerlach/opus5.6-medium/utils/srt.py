import json,re
L=json.load(open('app/timeline.json'))['lines'];o=[];n=1
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
for l in L:
    s=re.split(r'(?<=[.?!])\s+',l['text']);c=[]
    for x in s:
        w=x.split()
        k=-(-len(x)//80)
        for i in range(k):c.append(' '.join(w[i*len(w)//k:(i+1)*len(w)//k]))
    tot=sum(map(len,c));t=l['t0'];d=l['t1']-l['t0'];m=next((i for i,x in enumerate(c) if x=='Two lines.'),0) if 'tm' in l else 0
    for i,x in enumerate(c):
        if m:a,b,cc=(l['t0'],l['tm']-.55,c[:m]) if i<m else (l['tm'],l['t1'],c[m:]);tot=sum(map(len,cc));d=b-a;t=a if i==m else t
        e=t+d*len(x)/tot;o.append(f"{n}\n{f(t)} --> {f(e)}\n{x}\n");n+=1;t=e
open('out/film.srt','w').write('\n'.join(o).replace('M R I','MRI').replace('nineteen twenty-two','1922').replace('nineteen twenty-one','1921').replace('nineteen twenty-five','1925'))
