import json
ca,cb=json.load(open('events.json'))['cut']
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t%1*1000)
n=1;o=''
for l in json.load(open('cues.json'))['lines']:
    if l['id'][0]=='h':d_=(cb-ca)/30;l['s']=[v+d_ for v in l['s']];l['e']+=d_  # title card plays first
    for i,(s,x) in enumerate(zip(l['s'],l['text'])):
        e=l['s'][i+1]-.1 if i+1<len(l['s']) else l['e']
        w=x.split();k=max(1,-(-len(x)//84));c=-(-len(w)//k);p=[' '.join(w[j:j+c]) for j in range(0,len(w),c)];T=sum(map(len,p));t=s
        for q in p:
            d=(e-s)*len(q)/T;o+=f'{n}\n{f(t)} --> {f(t+d)}\n{q}\n\n';n+=1;t+=d
open('sub.srt','w').write(o)
