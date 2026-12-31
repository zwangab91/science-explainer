import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin');SR=24000
T=json.load(open('timeline.json'));L=T['lines'];A,_=sf.read('out/vo.wav',dtype='float32')
x=L[8]['text'].replace('Just thirty miles','Less than thirty miles');say=x.replace('Dicke','Dickey')
a,sr=k.create(say,voice='af_heart',speed=.95,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
n=int(L[8]['t0']*SR);e=int(L[9]['t0']*SR);print(len(a)/SR,(e-n)/SR);assert len(a)<e-n-SR*.4;A[n:e]=0;A[n:n+len(a)]=a;L[8]['text']=x;L[8]['t1']=round(L[8]['t0']+len(a)/SR,3)
sf.write('out/vo.wav',A,SR);json.dump(T,open('timeline.json','w'),indent=0);json.dump(T,open('web0/timeline.json','w'),indent=0)
s=json.load(open('script.json'));s[8][1]=x;json.dump(s,open('script.json','w'),indent=0)
