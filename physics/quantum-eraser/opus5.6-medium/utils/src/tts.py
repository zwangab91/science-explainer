import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');t=4.6;cues={};parts=[]
for i,txt,p in L:
    a,sr=k.create(txt,voice='af_heart',speed=.97,lang='en-us');a=np.asarray(a).squeeze()
    nz=np.where(np.abs(a)>.004)[0];a=a[max(0,nz[0]-400):nz[-1]+1800];a[-600:]*=np.linspace(1,0,600)
    sf.write(f'vo/{i}.wav',a,sr);cues[i]=(round(t,3),round(t+len(a)/sr,3),txt);parts.append((t,a));t+=len(a)/sr+p
out=np.zeros(int(t*sr)+sr,np.float32)
for s,a in parts: j=int(s*sr);out[j:j+len(a)]+=a
sf.write('vo/all.wav',out,sr);json.dump(dict(total=t,cues=cues),open('web/cues.json','w'),indent=0)
print('total',t,{i:c[0] for i,c in cues.items()})
