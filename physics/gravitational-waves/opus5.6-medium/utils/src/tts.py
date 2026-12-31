from paths import ROOT,WORK
import os; os.makedirs(WORK+'vo',exist_ok=True)
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
from kokoro_onnx.tokenizer import Tokenizer
Tk=Tokenizer()
D=ROOT+'models/'
k=Kokoro(D+'kokoro-v1.0.onnx',D+'voices-v1.0.bin')
v=sys.argv[1]; sp=float(sys.argv[2]); t=2.6 if len(sys.argv)<4 else float(sys.argv[3]); tl=[];out=[]
for id,x,p in L:
    if 'LIGO' in x: a,sr=k.create(Tk.phonemize(x,'en-us').replace('lˈiːɡoʊ','lˈaɪɡoʊ'),voice=v,speed=sp,is_phonemes=True)
    else: a,sr=k.create(x,voice=v,speed=sp,lang='en-us')
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
    sf.write(WORK+f'vo/{id}.wav',a,sr); d=len(a)/sr
    tl.append(dict(id=id,text=x,t0=round(t,3),t1=round(t+d,3))); t+=d+p
json.dump(tl,open(ROOT+'src/tl.json','w'),indent=0)
for e in tl: print(e['id'],e['t0'],e['t1'],e['text'][:50])
print('total',t)
