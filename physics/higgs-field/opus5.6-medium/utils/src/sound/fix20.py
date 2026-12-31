# re-voice line 20 only and place it in the same slot, so every other cue keeps its time
import os,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/');k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin')
v,sr=sf.read('v1/vo.wav',dtype='float32');J=json.load(open('v1/timeline.json'));l=J['lines'][20]
def mk(sp):
    a,_=k.create(S[20][1],voice='af_heart',speed=sp,lang='en-us');n=np.where(np.abs(a)>.01)[0];return a[max(0,n[0]-600):n[-1]+1800]
a=mk(.96);print(len(a)/sr,l['t1']-l['t0'])
i=int(round(l['t0']*sr));j=int(round(J['lines'][21]['t0']*sr));assert len(a)<j-i-.3*sr
v[i:j]=0;v[i:i+len(a)]=a;l['text']=S[20][1];l['t1']=round(l['t0']+len(a)/sr,3)
sf.write('out/vo.wav',v,sr);json.dump(J,open('timeline.json','w'),indent=0);print(l)
q=np.abs(a);w=240;e=[q[n:n+w].max()>.02 for n in range(0,len(q),w)];s=None
for n,x in enumerate(e+[True]):
    if not x and s is None:s=n
    if x and s is not None:
        if n-s>12:print('pause',round(s*.01,2),round(n*.01,2))
        s=None
