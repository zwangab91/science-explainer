import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../../models/kokoro-v1.0.onnx','../../models/voices-v1.0.bin');SR=24000
S=json.load(open('script.json'));out=[];t=0;L=[];parts=[]
fix={'2005':'two thousand five'}
for i,(s,x,g) in enumerate(S):
    y=x
    for a,b in fix.items():y=y.replace(a,b)
    y=y.replace('m c squared','M C squared')
    a,sr=k.create(y,voice='af_heart',speed=.96,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    parts.append(np.zeros(int(g*SR),'f'));t+=int(g*SR)
    L.append(dict(i=i,s=s,text=x,t0=round(t/SR,3),t1=round((t+len(a))/SR,3)));parts.append(a.astype('f'));t+=len(a)
    print(i,s,L[-1]['t0'],L[-1]['t1'])
parts.append(np.zeros(int(4.5*SR),'f'));t+=int(4.5*SR)
A=np.concatenate(parts);sf.write('out/vo.wav',A,SR);json.dump(dict(dur=round(t/SR,3),lines=L),open('timeline.json','w'),indent=0);print('dur',t/SR)
