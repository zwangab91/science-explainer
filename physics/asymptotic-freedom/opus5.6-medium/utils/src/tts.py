import json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
from script import LINES
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
V=sys.argv[1] if len(sys.argv)>1 else 'af_heart'
fix={'Wilczek':'vˈɪltʃɛk','Politzer':'pˈɑːlɪtsɚ'}
T=1.2;out=[];buf=[];cues={}
buf.append(np.zeros(int(T*24000)))
for id,t,g in LINES:
    ph=k.tokenizer.phonemize(t,'en-us')
    if 'Wilczek' in t:
        for w,p in fix.items():
            old=k.tokenizer.phonemize(w,'en-us').strip(); print(w,old,old in ph); ph=ph.replace(old,p)
    s,r=k.create(ph,voice=V,speed=0.93,is_phonemes=True)
    a=np.where(abs(s)>0.004)[0]; s=s[max(0,a[0]-600):a[-1]+1500]
    d=len(s)/r; cues[id]=[round(T,3),round(T+d,3),t]
    buf+= [s,np.zeros(int(g*r))]; T+=len(s)/r+int(g*r)/r
x=np.concatenate(buf); sf.write('audio/vo.wav',x,24000)
cues['END']=[len(x)/24000]*2+['']
json.dump(cues,open('web/cues.json','w'),indent=0)
for i,c in cues.items(): print(i,c[0],c[1])
print(sum(len(l[1].split()) for l in LINES),'words')
