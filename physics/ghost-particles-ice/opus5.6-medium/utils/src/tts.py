import json,numpy as np,soundfile as sf,os,hashlib
from kokoro_onnx import Kokoro
from script import S
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');SR=24000;t=1.6;A=np.zeros(SR*400,np.float32);tl=[];os.makedirs('out/v',exist_ok=True)
for i,(s,x,gap) in enumerate(S):
    f='out/v/'+hashlib.md5(x.encode()).hexdigest()[:10]+'.npy'
    if os.path.exists(f):a=np.load(f)
    else:
        p=k.tokenizer.phonemize(x,'en-us').replace('hˈæltsən','hˈælzən');a,sr=k.create(p,voice='af_heart',speed=.98,lang='en-us',is_phonemes=True);nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800];np.save(f,a)
    n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('app/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
print(t,sum(len(x.split()) for _,x,_ in S))
