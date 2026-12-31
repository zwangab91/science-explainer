# re-records single lines inside their own time slots; writes audio/vo2.wav and patch.json
import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
P=[('d5',1,1.04,"In nineteen thirty, a nineteen-year-old named Subrahmanyan Chandrasekhar worked on this at sea, bound from India to England."),
('e1',0,.99,"A few white dwarfs blow themselves to pieces before they ever reach that line."),
('e1',2,1.02,"And it falls in, at up to about a quarter of the speed of light.")]
w,sr=sf.read('audio/vo.wav');Q=json.load(open('cues.json'))['cues'];T=Tokenizer();k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin');out=[]
for id,n,sp,t in P:
    j=[x for x,q in enumerate(Q) if q['id']==id and q['i']==n][0];c=Q[j];nx=Q[j+1]['t0']
    a,_=k.create(T.phonemize(t,'en-us'),voice='af_heart',speed=sp,is_phonemes=True);nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    i=int(c['t0']*sr);print(id,n,'new',round(len(a)/sr,2),'old',round(c['t1']-c['t0'],2),'slot',round(nx-c['t0'],2));assert i+len(a)<nx*sr-.2*sr
    w[i:int(nx*sr)-100]=0;w[i:i+len(a)]=a;out.append(dict(id=id,i=n,t1=c['t0']+len(a)/sr,text=t))
sf.write('audio/vo2.wav',w,sr);json.dump(out,open('patch.json','w'),indent=1)
