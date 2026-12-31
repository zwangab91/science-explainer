import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import re
import json
C={}
for c in json.load(open('cues.json'))['cues']: C[(c['id'],c['i'])]=(c['t0'],c['t1'],c['text'])
def ts(t): m=int(round(t*1000));return '%02d:%02d:%02d,%03d'%(m//3600000,m//60000%60,m//1000%60,m%1000)
o=[];n=1
for (i,_),(a,b,t) in C.items():
    S=[t];U=[]
    for s in S:
        while len(s)>80:
            mid=len(s)//2;c=[m.end() for m in re.finditer(r', ',s)] or [m.end() for m in re.finditer(' ',s)];k=min(c,key=lambda q:abs(q-mid));k=k if 15<k<len(s)-15 else min([m.end() for m in re.finditer(' ',s)],key=lambda q:abs(q-mid));U.append(s[:k].strip());s=s[k:]
        U.append(s)
    V=[]
    for u in U:
        if V and len(V[-1])+len(u)<55:V[-1]+=' '+u
        else:V.append(u)
    tot=sum(map(len,V));t0=a
    for u in V:
        t1=t0+(b-a)*len(u)/tot;w=u
        if len(u)>42:
            k=min([m.start() for m in re.finditer(' ',u)],key=lambda q:abs(q-len(u)//2));w=u[:k]+'\n'+u[k+1:]
        o.append(f'{n}\n{ts(t0)} --> {ts(t1)}\n{w}\n');n+=1;t0=t1
open(_ROOT+"/deliver/Olbers' Paradox.srt",'w').write('\n'.join(o))
