import json,re,textwrap
from script import LINES
T=json.load(open('timing.json'))
def f(x): m=int(round(x*1000)); return f"{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}"
o=[]
for i,t,p in LINES:
    a,b=T[i]; parts=[]
    for s in re.findall(r'[^.?!]+[.?!]',t):
        s=s.strip()
        if parts and len(parts[-1])+len(s)<60: parts[-1]+=' '+s
        else: parts+= [s] if len(s)<=84 else textwrap.wrap(s,len(s)//2+8)
    L=sum(map(len,parts)); x=a
    for k,q in enumerate(parts):
        y=x+(b-a)*len(q)/L; w=[q] if len(q)<=50 else textwrap.wrap(q,len(q)//2+7); o.append(f"{len(o)+1}\n{f(x)} --> {f(y+(.25 if k==len(parts)-1 else 0))}\n"+"\n".join(w)); x=y
open('sub.srt','w').write("\n\n".join(o)+"\n"); print(len(o))
