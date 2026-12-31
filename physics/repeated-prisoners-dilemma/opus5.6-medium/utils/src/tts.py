import json,numpy as np,soundfile as sf,os,hashlib
from script import L
os.makedirs('out/tts',exist_ok=True);K=None;t=4.2;tl=[];SR=24000;A=np.zeros(SR*400,np.float32)
def say(x):
    global K
    h=f"out/tts/{hashlib.md5(x.encode()).hexdigest()[:12]}.wav"
    if not os.path.exists(h):
        from kokoro_onnx import Kokoro
        K=K or Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
        a,_=K.create(x,voice='af_heart',speed=1.0,lang='en-us');sf.write(h,a,SR)
    return sf.read(h,dtype='float32')[0]
for i,(s,x,gap) in enumerate(L):
    a=say(x);nz=np.where(np.abs(a)>0.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800];n=int(t*SR);A[n:n+len(a)]+=a
    tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,3),lines=tl),open('web/timeline.json','w'),indent=0);print('dur',t)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
