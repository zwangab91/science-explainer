# re-record line 27 only, in its original slot, so no picture timing moves
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin');SR=24000
T=json.load(open('web/timeline.json'));l=T['lines'][27];x=json.load(open('script.json'))[27][1]
def gen(s):
    a,_=k.create(s,voice='af_heart',speed=0.94,lang='en-us');nz=np.where(np.abs(a)>0.01)[0];return a[max(0,nz[0]-600):nz[-1]+1800]
A,_=sf.read('out/vo_old.wav',dtype='float32')
old=gen(l['text']);new=gen(x);n=round(l['t0']*SR)
print('regen matches old',np.abs(old-A[n:n+len(old)]).max(),'old',len(old)/SR,'new',len(new)/SR,'slot',T['lines'][28]['t0']-l['t0'])
nx=round(T['lines'][28]['t0']*SR);assert n+len(new)<nx-0.4*SR
A[n:nx-2]=0;A[n:n+len(new)]=new;sf.write('out/vo.wav',A,SR)
l['text']=x;l['t1']=round(l['t0']+len(new)/SR,3);json.dump(T,open('web/timeline.json','w'),indent=0)
def pauses(a):
    e=np.array([np.abs(a[i:i+240]).max() for i in range(0,len(a),240)])<.01;o=[];s=None
    for i,q in enumerate(e):
        if q and s is None:s=i
        if not q and s is not None:
            if i-s>15:o.append((s/100,i/100))
            s=None
    return o
print(pauses(old));print(pauses(new))
