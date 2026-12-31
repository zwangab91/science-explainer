import soundfile as sf,numpy as np,json,sys
from script import L
from kokoro_onnx import Kokoro
k=Kokoro("tts/kokoro-v1.0.onnx","tts/voices-v1.0.bin")
t=0.8;out=[];T=[]
for id,x,p in L:
    ph=k.tokenizer.phonemize(x.replace("Ising","Eezing"),"en-us")
    a,sr=k.create(ph,voice="af_heart",speed=0.97,is_phonemes=True)
    i=np.where(abs(a)>0.01)[0];a=a[max(0,i[0]-600):i[-1]+2400]
    T.append(dict(id=id,start=round(t,3),end=round(t+len(a)/sr,3),text=x,ph=ph));out.append((t,a));t+=len(a)/sr+p
b=np.zeros(int((t)*sr)+sr,np.float32)
for s,a in out:
    i=int(s*sr);b[i:i+len(a)]+=a
sf.write("vo.wav",b,sr);json.dump(dict(dur=t,lines=T),open("timing.json","w"),indent=0)
for l in T:print(l["id"],l["start"],l["end"],l["ph"])
print(t)
