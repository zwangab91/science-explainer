import json,re,os,hashlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
V='af_heart';sr=24000;k=None;os.makedirs('tc',exist_ok=True);os.makedirs('out',exist_ok=True)
def say(q):
    global k
    p='tc/'+hashlib.md5((V+q).encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        k=k or Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');x,_=k.create(q,voice=V,speed=1.0,lang='en-us');e=np.where(abs(x)>.008)[0];np.save(p,x[max(0,e[0]-300):e[-1]+1800])
    return np.load(p)
t=0;F=[];L=[]
for r in S:
    i,g,s=r[:3];q=re.split(r'(?<=[.?!])\s+',r[3] if len(r)>3 else s);F.append(np.zeros(int(g*sr)));t+=int(g*sr)/sr;o=dict(i=i,t0=round(t,3),text=s,s=[])
    for n,x in enumerate(q):
        y=say(x).copy();y[-900:]*=np.linspace(1,0,900);o['s'].append(round(t,3));F.append(y);t+=len(y)/sr
        if n<len(q)-1:F.append(np.zeros(int(.22*sr)));t+=int(.22*sr)/sr
    o['t1']=round(t,3);L.append(o);print(i,o['t0'],o['t1'],o['s'])
F.append(np.zeros(5*sr));t+=5;sf.write('out/vo.wav',np.concatenate(F),sr);json.dump(dict(lines=L,dur=round(t,2)),open('web/timeline.json','w'));print(t)
