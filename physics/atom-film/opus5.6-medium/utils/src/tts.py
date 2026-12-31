import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'src')
from script_v1 import L
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
V=sys.argv[1]; sp=float(sys.argv[2])
t=1.6; out=[]; T={}
for i,(id,x,g) in enumerate(L):
    ph=k.tokenizer.phonemize(x,'en-us')
    a,sr=k.create(ph,voice=V,speed=sp,lang='en-us',is_phonemes=True)
    nz=np.where(np.abs(a)>0.008)[0]; a=a[max(0,nz[0]-500):nz[-1]+1500]
    a[-600:]*=np.linspace(1,0,600)
    d=len(a)/sr; T[id]=[round(t,3),round(t+d,3)]; out.append((t,a)); print(id,round(t,2),round(d,2),ph)
    t+=d+g
N=np.zeros(int((t+.5)*sr),np.float32)
for s,a in out:
    i=int(s*sr); N[i:i+len(a)]+=a
sf.write('out/narr.wav',N,sr); T['END']=round(t,3); json.dump(T,open('out/t.json','w'),indent=0); print('END',t)
