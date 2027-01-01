import json,numpy as np,soundfile as sf,re,hashlib,os
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
from script import L
PH={'kˈɑːlməɡˌɔːɹɑːv':'kˌoʊlməɡˈɔːɹəf'}
T=Tokenizer();k=Kokoro("models/kokoro-v1.0.onnx","models/voices-v1.0.bin")
sr=24000;t=2.2;out=[np.zeros(int(t*sr))];cues=[]
HOLD={('g1',4):225.35,('g1',5):228.35,('h1',0):231.290,('h2',2):250.435} # these sentences start at fixed times, so the pictures around a corrected line stay in step
for id,tx,gap in L:
    ss=re.split(r'(?<=[.?!:]) ',tx)
    for i,p in enumerate(ss):
        ph=T.phonemize(p,"en-us")
        for a_,b_ in PH.items(): ph=ph.replace(a_,b_)
        cf='cache/v_'+hashlib.md5(ph.encode()).hexdigest()+'.npy'
        if os.path.exists(cf): a=np.load(cf)
        else: a,_=k.create(ph,voice="af_heart",speed=.96,is_phonemes=True);np.save(cf,a)
        nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
        if (id,i) in HOLD: d=int(round((HOLD[(id,i)]-t)*sr));assert d>-.1*sr,(id,i,d/sr);out.append(np.zeros(max(d,0)));out[-2]=out[-2][:d] if d<0 else out[-2];t+=d/sr
        g=gap if i==len(ss)-1 else .3
        cues.append(dict(id=id,i=i,t0=round(t,3),t1=round(t+len(a)/sr,3),text=p,ph=ph))
        out+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+int(g*sr)/sr
w=np.concatenate(out);sf.write("audio/vo.wav",w,sr)
json.dump(dict(dur=len(w)/sr,cues=cues),open("cues.json","w"),indent=0)
for c in cues:print(c["id"],c["i"],c["t0"],c["t1"],c["text"])
print(len(w)/sr)
