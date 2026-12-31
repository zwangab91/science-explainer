import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
R=R0;k=Kokoro(R+'models/kokoro-v1.0.onnx',R+'models/voices-v1.0.bin');os.makedirs(R+'work/vo',exist_ok=True)
ids=sys.argv[1:];tot=0
for i,t,p in L:
    if not ids or i in ids:
        a,sr=k.create(t,voice='af_heart',speed=.95,lang='en-us');a=np.asarray(a).squeeze();nz=np.where(np.abs(a)>.004)[0];a=a[max(0,nz[0]-400):nz[-1]+1800];a[-600:]*=np.linspace(1,0,600);sf.write(R+f'work/vo/{i}.wav',a,sr)
    d=sf.info(R+f'work/vo/{i}.wav').duration;tot+=d+p;print(i,round(d,2),end='  ')
print('\ntotal',tot)
