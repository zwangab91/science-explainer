import json,numpy as np,soundfile as sf,os
from concurrent.futures import ProcessPoolExecutor as E
from script import L
os.makedirs('vo',exist_ok=True)
K=None
def go(a):
    global K
    i,txt=a
    if K is None:
        from kokoro_onnx import Kokoro
        K=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
    x,sr=K.create(txt,voice='af_heart',speed=.96,lang='en-us');x=np.asarray(x).squeeze()
    nz=np.where(np.abs(x)>.004)[0];x=x[max(0,nz[0]-400):nz[-1]+1800];x[-600:]*=np.linspace(1,0,600)
    sf.write(f'vo/{i}.wav',x,sr);return i
if __name__=='__main__':
    old=json.load(open('vo/txt.json')) if os.path.exists('vo/txt.json') else {}
    todo=[(i,t) for i,t,_ in L if old.get(i)!=t]
    with E(4) as e:list(e.map(go,todo))
    json.dump({i:t for i,t,_ in L},open('vo/txt.json','w'))
    t=1.2;c={}
    for i,_,p in L:
        d=sf.info(f'vo/{i}.wav').duration;c[i]=(round(t,3),round(t+d,3));t+=d+p
    json.dump(dict(total=t,cues=c),open('vo/cues.json','w'),indent=0)
    print(round(t,1));print(c)
