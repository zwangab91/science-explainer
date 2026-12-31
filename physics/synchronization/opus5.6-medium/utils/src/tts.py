import json,numpy as np,soundfile as sf,re,os,hashlib
from kokoro_onnx import Kokoro
k=None;V='af_heart';sr=24000
os.makedirs('tc',exist_ok=True);os.makedirs('out',exist_ok=True)
def trim(x):
    e=np.where(np.abs(x)>0.008)[0];return x[max(0,e[0]-300):e[-1]+1800]
def say(q):
    global k
    p='tc/'+hashlib.md5((V+q).encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        k=k or Kokoro('m/kokoro-v1.0.onnx','m/voices-v1.0.bin')
        x,_=k.create(q,voice=V,speed=0.96,lang='en-us');np.save(p,trim(x))
    return np.load(p)
PAD={'Many can beat on their own.':39402}
SAY=json.load(open('say.json'))
t=0;full=[];L=[]
for i,g,s in json.load(open('script.json')):
    full.append(np.zeros(int(g*sr)));t+=int(g*sr)/sr;o=dict(i=i,t0=round(t,3),text=s,s=[])
    q=re.split(r'(?<=[.?])\s+',s)
    for n,x in enumerate(q):
        z=x
        for a_,b_ in SAY.items():z=z.replace(a_,b_)
        y=say(z).copy()
        if x in PAD:y=np.pad(y,(0,PAD[x]-len(y)))   # keeps every later sentence where it was
        y[-900:]*=np.linspace(1,0,900);o['s'].append(round(t,3));full.append(y);t+=len(y)/sr
        if n<len(q)-1:full.append(np.zeros(int(.24*sr)));t+=int(.24*sr)/sr
    o['t1']=round(t,3);L.append(o);print(o['i'],o['t0'],o['t1'],o['s'])
full.append(np.zeros(int(5*sr)));t+=5
sf.write('out/vo.wav',np.concatenate(full),sr);json.dump(dict(lines=L,dur=round(t,2)),open('web/timeline.json','w'));print(t)
