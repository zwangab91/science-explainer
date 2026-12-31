import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'src'); from script import S
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
t=.0; lead=3.2; t=lead; cues={}; chunks=[]
for id,tx,p in S:
    s,r=k.create(tx,voice='af_heart',speed=.98,lang='en-us')
    e=np.convolve(np.abs(s),np.ones(480)/480,'same'); w=np.where(e>.004)[0]; s=s[max(0,w[0]-600):w[-1]+1400]
    s[-600:]*=np.linspace(1,0,600)
    cues[id]=dict(s=round(t,3),e=round(t+len(s)/r,3),text=tx); chunks.append((t,s)); t+=len(s)/r+p
out=np.zeros(int(t*r)+1)
for a,s in chunks: i=int(a*r); out[i:i+len(s)]+=s
sf.write('audio/vo.wav',out,r); cues['END']=dict(s=round(t,3)); json.dump(cues,open('src/cues.json','w'),indent=0)
print(t)
for i,c in cues.items(): print(i,c['s'],c.get('e'),end=' | ')
