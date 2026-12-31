import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');SR=24000;t=1.4;A=np.zeros(SR*400,np.float32);tl=[]
OLD=json.load(open('out/tl_old.json'))
for i,(s,x,gap) in enumerate(S):
    t=OLD['lines'][i]['t0'] # keep every line's start time, so only changed shots need rendering
    x2=x
    a,sr=k.create(x2,voice='af_heart',speed=.95,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
t=OLD['dur'];sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('app/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
print(t)
