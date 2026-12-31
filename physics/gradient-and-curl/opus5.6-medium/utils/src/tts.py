import sys, json, numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
from script import LINES
VOICE=sys.argv[1] if len(sys.argv)>1 else 'af_heart'; SPEED=float(sys.argv[2]) if len(sys.argv)>2 else 0.94
only=sys.argv[3].split(',') if len(sys.argv)>3 else None
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin'); os.makedirs(f'vo/{VOICE}',exist_ok=True)
tot=0; T={}
t=1.6
for id,txt,p in LINES:
    f=f'vo/{VOICE}/{id}.wav'
    if only is None or id in only:
        a,sr=k.create(txt,voice=VOICE,speed=SPEED,lang='en-gb' if VOICE[0]=='b' else 'en-us')
        nz=np.where(np.abs(a)>0.004)[0]; a=a[max(0,nz[0]-600):nz[-1]+2400]
        a[-1200:]*=np.linspace(1,0,1200)
        sf.write(f,a,sr)
    if os.path.exists(f):
        d=sf.info(f).duration
        if t<2: pass
        T[id]=[round(t,3),round(t+d,3)]; t+=d+p
json.dump(T,open('timing.json','w'),indent=0)
print('total',t); print(T)
