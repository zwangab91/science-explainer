# Records the narration: out/vo.wav and web/timeline.json (start and end of every line).
# The start of each line is fixed in line-starts.json (in samples and in seconds). They come from the first recording; two lines were
# reworded later and recorded into the same places, so that nothing after them moved.
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');S=json.load(open('line-starts.json'));SR=S['rate'];A=np.zeros(S['samples'],np.float32);tl=[]
for i,((s,x,gap),n) in enumerate(zip(L,S['starts'])):
    a,sr=k.create(x,voice='af_heart',speed=0.97,lang='en-us');assert sr==SR
    nz=np.where(np.abs(a)>0.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800];A[n:n+len(a)]+=a[:len(A)-n]
    tl.append(dict(i=i,scene=s,text=x,t0=round(S['seconds'][i],3),t1=round(S['seconds'][i]+len(a)/SR,3)))
A[S['cut'][0]:S['cut'][1]]=0 # a few silent samples trimmed when the two lines were replaced
sf.write('out/vo.wav',A,SR);json.dump(dict(dur=S['dur'],lines=tl),open('web/timeline.json','w'),indent=0)
