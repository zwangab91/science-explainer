"""Records the narration (Kokoro, voice af_heart): out/vo.wav and app/timeline.json.
The whole script is read once, which sets all timings. Two lines were corrected later and were read again
inside the time slot of the line they replace, so nothing else in the film moved."""
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
# the first wording of the two corrected lines (it only sets the length of their slots; it is not heard in the film)
FIRST={5:"The light made down here has a terrible time getting out. It's knocked from particle to particle, in every direction, and its energy takes something like a hundred thousand years to reach the surface.",
 20:"So how does anyone know you exist? They build something enormous, and they wait. Under a mountain in Japan, fifty thousand tons of pure water sit in the dark, watched by eleven thousand golden eyes."}
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');SR=24000
def say(x,sp):
    a,sr=k.create(x,voice='af_heart',speed=sp,lang='en-us');nz=np.where(np.abs(a)>.01)[0];return a[max(0,nz[0]-600):nz[-1]+1800]
t=1.6;A=np.zeros(SR*400,np.float32);tl=[]
for i,(s,x,gap) in enumerate(S):
    x=FIRST.get(i,x);a=say(x,.95);n=int(t*SR);A[n:n+len(a)]+=a
    tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo_first.wav',A[:int(t*SR)],SR);A,_=sf.read('out/vo_first.wav',dtype='float32')
for i in FIRST:
    l=tl[i];slot=l['t1']-l['t0'];sp=.95
    for _ in range(8):   # a little faster until it fits the slot
        a=say(S[i][1],sp)
        if len(a)/SR<=slot+.12:break
        sp+=.02
    n=int(l['t0']*SR);e=int((tl[i+1]['t0']-.02)*SR);A[n:e]=0;A[n:n+len(a)]=a;l['text']=S[i][1]
    print('line',i,'speed %.2f'%sp,'length %.2f'%(len(a)/SR),'slot %.2f'%slot)
sf.write('out/vo.wav',A,SR);json.dump(dict(dur=round(t,2),lines=tl),open('app/timeline.json','w'),indent=0)
