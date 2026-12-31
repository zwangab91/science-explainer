import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
v,sp=sys.argv[1],float(sys.argv[2])
k=Kokoro('../models/kokoro-v1.0.onnx','../models/voices-v1.0.bin')
old=json.load(open('vo/cues0.json'))['cues'];ids=list(old);t=0.8;cues={};parts=[]
for i,txt,p in L:
    t=old[i][0]
    a,sr=k.create(txt,voice=v,speed=sp,lang='en-us')
    a=np.asarray(a).squeeze()
    nz=np.where(np.abs(a)>0.004)[0];a=a[max(0,nz[0]-400):nz[-1]+1800]
    f=600;a[-f:]*=np.linspace(1,0,f)
    cues[i]=(round(t,3),round(t+len(a)/sr,3));parts.append((t,a));t+=len(a)/sr+p
    k2=ids.index(i)+1;nx=old[ids[k2]][0] if k2<len(ids) else 226
    if i in('s2','s5','s6','p4','p5','c6','d2','e2','e3','e4','f2'): print(i,'ends',round(t-p,2),'next',nx)
out=np.zeros(int(t*sr)+sr,np.float32)
for s,a in parts:
    j=int(s*sr);out[j:j+len(a)]+=a
sf.write(f'vo/{v}.wav',out,sr);json.dump(dict(total=t,cues=cues),open('vo/cues.json','w'),indent=0)
print(v,t);print(cues)
