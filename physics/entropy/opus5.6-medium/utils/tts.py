import json,numpy as np,soundfile as sf,os,hashlib
from kokoro_onnx import Kokoro
k=Kokoro('../tts/kokoro-v1.0.onnx','../tts/voices-v1.0.bin');os.makedirs('tc',exist_ok=True)
SR=24000;t=0.9;tl=[];A=np.zeros(SR*400,'f4')
for i,(s,x,gap) in enumerate(json.load(open('script.json'))):
    f='tc/'+hashlib.md5(x.encode()).hexdigest()+'.npy'
    if not os.path.exists(f):
        a,_=k.create(x,voice='af_heart',speed=.93,lang='en-us');nz=np.where(np.abs(a)>.01)[0];np.save(f,a[max(0,nz[0]-600):nz[-1]+1800])
    a=np.load(f);n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('timeline.json','w'),indent=0)
for l in tl:print(l['scene'],l['t0'],l['t1'])
print(t,sum(len(l['text'].split()) for l in tl))
