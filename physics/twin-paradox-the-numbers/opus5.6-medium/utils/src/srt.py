# Captions from cues.json: numbers in figures, lines broken at commas.
import json,re
Q=json.load(open('cues.json'));ca,cb=Q['cut'];H=(cb-ca)/30
W={w:i for i,w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen'.split())};N='|'.join(W);T={'twenty':20,'sixty':60,'eighty':80,'ninety':90,'thirty':30}
def fig(x):
    x=re.sub(r'(?i)nineteen seventy one','1971',x);x=re.sub(r'(?i)a hundred and sixty percent','160%',x)
    x=re.sub(rf'(?i)\b({"|".join(T)}) ({N}) point ({N}) percent',lambda m:f'{T[m[1].lower()]+W[m[2]]}.{W[m[3]]}%',x)
    x=re.sub(rf'(?i)\b({"|".join(T)}) ({N}) percent',lambda m:f'{T[m[1].lower()]+W[m[2]]}%',x);x=re.sub(rf'(?i)\b({"|".join(T)}) percent',lambda m:f'{T[m[1].lower()]}%',x)
    x=re.sub(rf'(?i)\b({N}) point ({N})\b',lambda m:f'{W[m[1].lower()]}.{W[m[2]]}',x);x=re.sub(rf'(?i)\bpoint ({N})\b',lambda m:f'0.{W[m[1]]}',x)
    return x
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
def split(w):   # at most 84 letters; prefer a comma near the middle
    x=' '.join(w)
    if len(x)<=84:return[w]
    b=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(x)/2)-(22 if w[i-1][-1] in ',:;' else 0)+(6 if w[i-1] in('the','a','and','of','so','to') else 0));return split(w[:b])+split(w[b:])
n=1;o=''
for l in Q['lines']:
    d_=H if l['id'][0]=='h' else 0
    for i,(s,x) in enumerate(zip(l['s'],l['text'])):
        e=min(l['s'][i+1]-.1,s+max(1.2,len(x)/9)) if i+1<len(l['s']) else l['e'];s+=d_;e+=d_;p=split(x.split());T_=sum(len(' '.join(q)) for q in p);t=s
        for q in p:
            q=' '.join(q);d=(e-s)*len(q)/T_;q=fig(q);o+=f'{n}\n{f(t)} --> {f(t+d-.04)}\n{q}\n\n';n+=1;t+=d
open('sub.srt','w').write(o)
