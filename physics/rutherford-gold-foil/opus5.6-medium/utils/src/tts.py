import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # run from the package folder
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin');SR=24000;t=1.6;A=np.zeros(SR*400,np.float32);tl=[]
for i,(s,x,gap) in enumerate(S):
    x2=x
    a,sr=k.create(x2,voice='af_heart',speed=.95,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(t*SR);A[n:n+len(a)]+=a;tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('work/vo.wav',A[:int(t*SR)],SR);json.dump(dict(dur=round(t,2),lines=tl),open('src/timeline.json','w'),indent=0)
for l in tl:print(l['i'],l['scene'],l['t0'],l['t1'])
print(t)
