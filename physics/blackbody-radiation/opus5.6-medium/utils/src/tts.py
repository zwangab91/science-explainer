# Records the narration, exactly as it was done for the film:
# 1. every line of script-first.json is spoken and placed one after the other; this fixes all the timing of the film.
# 2. one line (number 27, the temperature of Betelgeuse) was corrected later. It is spoken again with the wording in
#    script.json and put in the same place, so no picture had to move.
# Writes out/vo.wav and web/timeline.json. "python tts.py line N" speaks one line only and compares it with audio/narration.flac.
import json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
os.makedirs('out',exist_ok=True)
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin');SR=24000
def say(x):
    a,_=k.create(x,voice='af_heart',speed=0.94,lang='en-us');nz=np.where(np.abs(a)>0.01)[0];return a[max(0,nz[0]-600):nz[-1]+1800]
F=json.load(open('script-first.json'));S=json.load(open('script.json'))
if len(sys.argv)>1:
    i=int(sys.argv[2]);t=json.load(open('web/timeline.json'))['lines'][i];r,_=sf.read('../audio/narration.flac',dtype='float32');a=say(S[i][1]);n=round(t['t0']*SR)
    for o in range(-13,14):   # the times are rounded to a thousandth of a second
        d=np.abs(a-r[n+o:n+o+len(a)]).max()
        if o==-13 or d<best:best=d
    print('line',i,'length',round(len(a)/SR,3),'s, film',round(t['t1']-t['t0'],3),'s, largest difference',f'{best:.6f}','(one 16-bit step is 0.000031)');sys.exit()
t=0.7;tl=[];A=np.zeros(SR*400,np.float32)
for i,(s,x,gap) in enumerate(F):
    a=say(x);n=int(t*SR);A[n:n+len(a)]+=a
    tl.append(dict(i=i,scene=s,text=x,t0=round(t,3),t1=round(t+len(a)/SR,3)));t+=len(a)/SR+gap
sf.write('out/vo_first.wav',A[:int(t*SR)],SR);T=dict(dur=t,lines=tl)
A,_=sf.read('out/vo_first.wav',dtype='float32')
for i in range(len(F)):
    if F[i][1]==S[i][1]:continue
    l=tl[i];new=say(S[i][1]);n=round(l['t0']*SR);nx=round(tl[i+1]['t0']*SR);assert n+len(new)<nx-0.4*SR
    A[n:nx-2]=0;A[n:n+len(new)]=new;l['text']=S[i][1];l['t1']=round(l['t0']+len(new)/SR,3)
sf.write('out/vo.wav',A,SR);json.dump(T,open('web/timeline.json','w'),indent=0)
