import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
from script import L
PH={'ˈɑːlbɚz':'ˈoʊlbɚz','klˈoʊs':'klˈoʊz'}
T=Tokenizer();k=Kokoro(_ROOT+"/vo/kokoro-v1.0.onnx",_ROOT+"/vo/voices-v1.0.bin")
sr=24000;t=1.6;out=[np.zeros(int(t*sr))];cues=[]
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!:]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us")
        for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
        cf=_ROOT+'/vo/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.95,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        g=gap if i==len(ss)-1 else .3
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write(_ROOT+"/vo/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"])
print(len(w)/sr)
