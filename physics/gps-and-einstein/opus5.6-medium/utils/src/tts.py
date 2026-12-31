import json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','models','');k=Kokoro(D+'kokoro-v1.0.onnx',D+'voices-v1.0.bin');SR=24000;t=1.2;A=np.zeros(SR*400,np.float32);tl=[]
for i,(s,x,gap) in enumerate(S):
    a,sr=k.create(x,voice='af_heart',speed=1.0,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('web/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
print(t)
