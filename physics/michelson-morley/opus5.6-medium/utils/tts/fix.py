import soundfile as sf, numpy as np, json
from kokoro_onnx import Kokoro
k=Kokoro("../dl/kokoro-v1.0.onnx","../dl/voices-v1.0.bin")
ph=k.tokenizer.phonemize("Albert Michelson and Edward Morley built that race, for light.","en-us"); assert "mˈɪtʃɛlsən" in ph
a,sr=k.create(ph.replace("mˈɪtʃɛlsən","mˈaɪkəlsən"),voice="af_heart",speed=.95,is_phonemes=True)
nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
v,_=sf.read("voice.wav"); T={l["id"]:l for l in json.load(open("timeline.json"))["lines"]}
i=int(T["c1"]["s"]*sr); j=int(T["c2"]["s"]*sr); print(len(a)/sr,(j-i)/sr); assert i+len(a)<j-2400
v[i:j]=0; v[i:i+len(a)]=a; sf.write("voice.wav",v,sr,subtype="FLOAT")
for l in T.values():
    p=k.tokenizer.phonemize(l["text"],"en-us"); print(l["id"],p)
