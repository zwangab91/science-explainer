import json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
import re,os
os.makedirs('a',exist_ok=True)
t=0;out=[];sr=24000;V=sys.argv[1]
def trim(x):
    e=np.where(np.abs(x)>0.008)[0];return x[max(0,e[0]-300):e[-1]+1800]
import hashlib
SLOW={'c4','x2','x3','n1','n2','n3','n4','x4','v1','v2','v3'}   # the working is read more slowly, with longer breaths
os.makedirs('tc',exist_ok=True)
def say(q,v):
    p='tc/'+hashlib.md5((V+q+str(v)).encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        x,_=k.create(q,voice=V,speed=v,lang='en-us');np.save(p,trim(x))
    return np.load(p)
full=[]
MK={}
for l in open('script.txt'):
    i,g,s=l.strip().split('|');v,gap=(.89,.38) if i in SLOW else (.91,.32)
    t+=float(g);full.append(np.zeros(int(float(g)*sr)));st=t;S=[];tx=[];raw=re.split(r'(?<=[.?}])\s+(?!\{[0-9.]+\})',s)
    for n,r in enumerate(raw):
        q=re.sub(r'\{[^}]*\}','',r).strip();ex=.85*sum(float(z) for z in re.findall(r'\{([0-9.]+)\}',r))
        for z in re.findall(r'\{#(\w+)\}',r):MK[z]=round(t,3)
        x=say(q,v);x=x*np.minimum(1,np.arange(len(x))[::-1]/900)
        S.append(round(t,3));tx.append(q);full.append(x);t+=len(x)/sr
        w=int((ex+(gap if n<len(raw)-1 else 0))*sr);full.append(np.zeros(w));t+=w/sr
    out.append(dict(id=i,t=round(st,3),e=round(t-ex,3),s=S,text=tx))
full.append(np.zeros(5*sr));sf.write('a/vo.wav',np.concatenate(full),sr)
json.dump(dict(lines=out,marks=MK,dur=round(t+5,2)),open('cues.json','w'),indent=0)
for o in out:print(o['id'],o['t'],o['e'],o['s'])
print(t+5)
