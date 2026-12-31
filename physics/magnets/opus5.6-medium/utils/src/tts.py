"""Records the narration: vo.wav (24 kHz) and timing.json (start and end of every line).
The first reading used the words in script.py. Three lines were then reworded and recorded into the same places, so
the timing of the rest of the film did not move."""
import soundfile as sf,numpy as np,json
from script import L
from kokoro_onnx import Kokoro
k=Kokoro("tts/kokoro-v1.0.onnx","tts/voices-v1.0.bin")
def say(x,speed=.97):
    ph=k.tokenizer.phonemize(x.replace("Ising","Eezing"),"en-us")
    a,sr=k.create(ph,voice="af_heart",speed=speed,is_phonemes=True)
    i=np.where(abs(a)>0.01)[0];return ph,a[max(0,i[0]-600):i[-1]+2400],sr
t=0.8;out=[];T=[]
for id,x,p in L:
    ph,a,sr=say(x)
    T.append(dict(id=id,start=round(t,3),end=round(t+len(a)/sr,3),text=x,ph=ph));out.append((t,a));t+=len(a)/sr+p
b=np.zeros(int((t)*sr)+sr,np.float32)
for s,a in out:
    i=int(s*sr);b[i:i+len(a)]+=a
# reworded lines: (new words, speed). m5 is a kept recording, see BUILD.md
NEW=dict(m5=("So it's a tug of war: agreement, versus noise.",None),
 m6=("This is called the Ising model. Let's play it with more than two hundred thousand atoms.",1.0),
 e2=("Golden islands in a blue sea. Blue lakes on the golden islands. Golden islets in the blue lakes.",.97))
for l,(s,old) in zip(T,out):
    if l["id"] in NEW:
        x,sp=NEW[l["id"]];a=say(x,sp)[1] if sp else sf.read("../audio/line-m5.flac",dtype="float32")[0]
        s=l["start"];i=int(s*sr);b[i:i+len(old)]=0;b[i:i+len(a)]=a;l["text"]=x;l["end"]=s+len(a)/sr
sf.write("vo.wav",b,sr)
# mix.py plays the last line 0.42 s later than it stands in vo.wav; the captions follow the mix
T[-1]["start"]+=.42;T[-1]["end"]+=.42
json.dump(dict(dur=t,lines=T),open("timing.json","w"),indent=0)
for l in T:print(l["id"],l["start"],l["end"],l["text"])
