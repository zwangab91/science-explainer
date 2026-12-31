import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
from kokoro_onnx.tokenizer import Tokenizer
T=Tokenizer()
def ph(x):
    p=T.phonemize(x,'en-us')
    for w,q in {'Hyades':'hˈaɪədˌiːz','Sobral':'soʊbɹˈɑːl','Principe':'pɹˈɪnsɪpeɪ'}.items():
        if w in x:
            o=T.phonemize(w,'en-us').strip();assert o.replace('ˈ','') in p.replace('ˈ','') or print('MISS',w,o,p);import re;p=re.sub(''.join('ˈ?ˌ?'+re.escape(c) for c in o if c not in 'ˈˌ'),q,p)
    return p
L=json.load(open('script.json'));t=0.7;out=[];tl=[];SR=24000
A=np.zeros(SR*400,np.float32)
for i,(s,x,gap) in enumerate(L):
    a,sr=k.create(ph(x),is_phonemes=True,voice='af_heart',speed=0.94,lang='en-us')
    nz=np.where(np.abs(a)>0.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(t*SR);A[n:n+len(a)]+=a
    tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR)
json.dump(dict(dur=t,lines=tl),open('web/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'],l['text'][:40])
print(t)
