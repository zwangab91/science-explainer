import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,ROOT+'/src')
from script import L
from kokoro_onnx import Kokoro
k=Kokoro(ROOT+'/dl/kokoro.onnx',ROOT+'/dl/voices.bin')
t=0.8;out=[];pos=0;cues=[];sr=24000
buf=[np.zeros(int(.8*sr),np.float32)]
for i,txt,p,sc in L:
    a,sr=k.create(txt,voice='af_heart',speed=0.88,lang='en-us')
    nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400]
    cues.append(dict(id=i,text=txt,scene=sc,start=round(t,3),end=round(t+len(a)/sr,3)))
    buf+= [a.astype(np.float32),np.zeros(int(p*sr),np.float32)];t+=len(a)/sr+int(p*sr)/sr
json.dump(dict(cues=cues,total=t),open(ROOT+'/out/cues.json','w'),indent=0)
sf.write(ROOT+'/out/vo.wav',np.concatenate(buf),sr)
for c in cues:print(c['id'],c['scene'],c['start'],c['end'],round(len(c['text'].split())/(c['end']-c['start'])*60))
print(t)
