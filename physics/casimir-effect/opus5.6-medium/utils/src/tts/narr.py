from kokoro_onnx import Kokoro
import soundfile as sf,json,numpy as np
k=Kokoro("../../models/kokoro-v1.0.onnx","../../models/voices-v1.0.bin")
t=4.0;cues={};out=[np.zeros(int(24000*t))]
for i,s,g in json.load(open("script.json")):
    a,r=k.create(s.replace("1948","nineteen forty-eight").replace("1997","nineteen ninety-seven").replace("Lamoreaux","Lamoroh"),voice="af_heart",speed=0.93,lang="en-us")
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+2400]
    a=a*np.minimum(1,np.minimum(np.arange(len(a)),np.arange(len(a))[::-1])/300)
    cues[i]=[round(t,3),round(t+len(a)/r,3),s];out+=[a,np.zeros(int(g*r))];t=sum(map(len,out))/r
sf.write("../../work/narr.wav",np.concatenate(out),24000)
cues["END"]=[t,t,""];json.dump(cues,open("../../work/cues.json","w"),indent=0)
for c,v in cues.items():print(c,v[0],v[1])
