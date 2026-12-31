from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
c={c['id']:c for c in json.load(open('timing.json'))['cues']};p=k.tokenizer.phonemize(c['e1']['text'],'en-us').replace('klˈoʊs','klˈoʊz');print(p)
a,_=k.create(p,voice='af_heart',speed=1.0,is_phonemes=True)
nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400]
v,sr=sf.read('voice.wav');i=int(c['e1']['s']*sr);j=int(c['e2']['s']*sr)-100;print(len(a)/sr,(j-i)/sr,c['e1']['e']-c['e1']['s']);assert len(a)<j-i
v[i:j]=0;v[i:i+len(a)]=a;sf.write('voice.wav',v,sr)
for q in c.values():
    if q['text']:print(q['id'],k.tokenizer.phonemize(q['text'],'en-us'))
