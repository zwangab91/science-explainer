import json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
import re,os
os.makedirs('a',exist_ok=True)
t=0;out=[];sr=24000;V=sys.argv[1]
def trim(x):
    e=np.where(np.abs(x)>0.008)[0];return x[max(0,e[0]-300):e[-1]+1800]
import hashlib
os.makedirs('tc',exist_ok=True)
def say(q):
    p='tc/'+hashlib.md5((V+q).encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        x,_=k.create(q,voice=V,speed=0.94,lang='en-us');np.save(p,trim(x))
    return np.load(p)
full=[]
for l in open('script.txt'):
    i,g,s=l.strip().split('|');sents=re.split(r'(?<=[.?])\s+',s)
    t+=float(g);full.append(np.zeros(int(float(g)*sr)));st=t;S=[]
    for n,q in enumerate(sents):
        x=say(q)
        x=np.concatenate([x*np.minimum(1,np.arange(len(x))[::-1]/900)])
        S.append(round(t,3));full.append(x);t+=len(x)/sr
        if n<len(sents)-1: full.append(np.zeros(int(.26*sr)));t+=int(.26*sr)/sr
    out.append(dict(id=i,t=round(st,3),e=round(t,3),s=S,text=sents))
full.append(np.zeros(5*sr));sf.write('a/vo.wav',np.concatenate(full),sr)
json.dump(dict(lines=out,dur=round(t+5,2)),open('cues.json','w'),indent=0)
for o in out:print(o['id'],o['t'],o['e'],o['s'])
print(t+5)
