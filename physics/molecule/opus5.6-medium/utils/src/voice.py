import sys,json,numpy as np,soundfile as sf; sys.path.insert(0,'src')
from kokoro_onnx import Kokoro; from script import LINES
k=Kokoro('audio/kokoro-v1.0.onnx','audio/voices-v1.0.bin'); V=sys.argv[1]; t=1.0; cues=[]; tr=[]
for id,txt,p in LINES:
    s,sr=k.create(txt,voice=V,speed=.92,lang='en-us' if V[0]=='a' else 'en-gb')
    a=np.where(abs(s)>.01)[0]; s=s[max(0,a[0]-600):a[-1]+2400]
    cues.append((id,round(t,3),round(t+len(s)/sr,3))); tr.append((t,s)); t+=len(s)/sr+p
out=np.zeros(int((t+.5)*sr),np.float32)
for a,s in tr: i=int(a*sr); out[i:i+len(s)]+=s
sf.write(f'audio/voice_{V}.wav',out,sr); json.dump(dict(cues=cues,total=t),open('audio/cues.json','w'))
print(V,t); [print(c) for c in cues]
print(k.tokenizer.phonemize("tea evaporated oxygen neighbour Nitrogen lopsided",'en-us'))
