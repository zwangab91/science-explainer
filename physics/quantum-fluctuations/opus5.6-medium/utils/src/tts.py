import os,sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L,TAIL
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','models')
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V='af_heart';t=0;T={};out=[]
for i,g,x in L:
    ph=k.tokenizer.phonemize(x,'en-us')
    ph=ph.replace('lˈiːɡoʊ','lˈaɪɡoʊ')
    a,sr=k.create(ph,voice=V,speed=0.93,is_phonemes=True)
    nz=np.where(np.abs(a)>0.008)[0]; a=a[max(0,nz[0]-800):nz[-1]+2400]
    sf.write(f'au/{i}.wav',a,sr); t+=g; T[i]=[round(t,3),round(t+len(a)/sr,3)]; t+=len(a)/sr
T['total']=t+TAIL; json.dump(T,open('timing.json','w'),indent=0)
for a in T.items(): print(*a)
