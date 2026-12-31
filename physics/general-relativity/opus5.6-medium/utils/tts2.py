import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
SR=24000
import sys
T=json.load(open('web/timeline.json'));L=T['lines'];A,_=sf.read('out/vo.wav',dtype='float32')
new={27:"That is falling. Nothing pulled the apple down. It went straight, through warped time.",
29:"And the clocks on GPS satellites run fast, by nearly thirty-nine millionths of a second a day. So before launch, engineers set them to tick slightly slow. That way, they keep time with clocks on the ground."}
for i,x in new.items():
    a,sr=k.create(x,voice='af_heart',speed=0.94 if i==27 else .97,lang='en-us');nz=np.where(np.abs(a)>0.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    n=int(L[i]['t0']*SR);e=int(L[i+1]['t0']*SR);assert len(a)<e-n-SR*.3,(i,len(a)/SR,(e-n)/SR);A[n:e]=0;A[n:n+len(a)]=a;L[i]['text']=x;L[i]['t1']=round(L[i]['t0']+len(a)/SR,3);print(i,L[i]['t0'],L[i]['t1'],L[i+1]['t0'])
sf.write('out/vo.wav',A,SR);json.dump(T,open('web/timeline.json','w'),indent=0)
