import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S,FIX
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin');SR=24000;t=1.6;A=np.zeros(SR*400,np.float32);tl=[]
for i,(s,x,gap) in enumerate(S):
    x2=x
    ph=k.tokenizer.phonemize(x2,'en-us')
    if any(w in x2 for w in('Gerlach','Goudsmit')):print(ph)
    for q,r in FIX:ph=ph.replace(q,r)
    a,sr=k.create(ph,voice='af_heart',speed=.95,lang='en-us',is_phonemes=True);nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('app/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
print(t)
