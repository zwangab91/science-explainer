import json,numpy as np,soundfile as sf,re,os,hashlib
from kokoro_onnx import Kokoro
k=None;V='af_heart';sr=24000
os.makedirs('tc',exist_ok=True);os.makedirs('out',exist_ok=True)
def trim(x):
    e=np.where(np.abs(x)>0.008)[0];return x[max(0,e[0]-300):e[-1]+1800]
# lines reworded after the fact-check keep the slot of the first recording, so that the pictures stay in step:
# start of the sentence: (slot in samples, seconds the voice starts earlier, speed)
SLOT={'In nineteen fifty-one':(149424,.38,1.0),'This film reached':(70263,0,.96),"It isn't just":(42505,0,.96)}
def say(q,v=.96):
    global k
    p='tc/'+hashlib.md5((V+q+('' if v==.96 else str(v))).encode()).hexdigest()+'.npy'
    if not os.path.exists(p):
        k=k or Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
        x,_=k.create(q,voice=V,speed=v,lang='en-us');np.save(p,trim(x))
    return np.load(p)
t=0;put=[];L=[]
for i,g,s in json.load(open('script.json')):
    t+=int(g*sr)/sr;o=dict(i=i,t0=round(t,3),text=s,s=[],v=[])
    q=re.split(r'(?<=[.?])\s+',s)
    for n,x in enumerate(q):
        f=next((SLOT[k] for k in SLOT if x.startswith(k)),None);y=say(x,f[2] if f else .96).copy();y[-900:]*=np.linspace(1,0,900)
        b=t-(f[1] if f else 0);put.append((b,y));o['s'].append(round(t,3));o['v'].append(round(b,3));t+=(f[0] if f else len(y))/sr;end=max(t,b+len(y)/sr)
        if n<len(q)-1:t+=int(.24*sr)/sr
    o['t1']=round(t,3);o['end']=round(end,3);L.append(o);print(o['i'],o['t0'],o['t1'],o['s'])
t+=5;full=np.zeros(round(t*sr))
for b,y in put:k=round(b*sr);full[k:k+len(y)]+=y
sf.write('out/vo.wav',full,sr);json.dump(dict(lines=L,dur=round(t,2)),open('web/timeline.json','w'));print(t)
