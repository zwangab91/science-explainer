import os,json,numpy as np,soundfile as sf,sys
from concurrent.futures import ThreadPoolExecutor
from kokoro_onnx import Kokoro
from script_first_cut import S
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../models/');k=Kokoro(M+'kokoro-v1.0.onnx',M+'voices-v1.0.bin');SR=24000;TAIL=4.2
t=0;L=[];P=[]
for i,(g,x) in enumerate(S):
    y=x.replace('2012','twenty twelve')
    a,_=k.create(y,voice='af_heart',speed=.96,lang='en-us');nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    P.append(np.zeros(int(g*SR),'f'));t+=int(g*SR);L.append(dict(i=i,text=x,t0=round(t/SR,3),t1=round((t+len(a))/SR,3)));P.append(a.astype('f'));t+=len(a);print(i,L[-1]['t0'],L[-1]['t1'])
P.append(np.zeros(int(TAIL*SR),'f'));t+=int(TAIL*SR)
sf.write('v1/vo.wav',np.concatenate(P),SR);json.dump(dict(dur=round(t/SR,3),lines=L),open('v1/timeline.json','w'),indent=0);print('dur',t/SR)
