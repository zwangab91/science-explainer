import sys,os
sys.path.insert(0,'/root/bh/src')
from script import L
from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro('/root/bh/dl/kokoro-v1.0.onnx','/root/bh/dl/voices-v1.0.bin')
v=sys.argv[1];sp=float(sys.argv[2]);ids=sys.argv[3:]
os.makedirs(f'/root/bh/out/vo_{v}',exist_ok=True)
tot=0
for i,t,p in L:
    if ids and i not in ids: continue
    a,sr=k.create(t,voice=v,speed=sp,lang='en-us');sf.write(f'/root/bh/out/vo_{v}/{i}.wav',a,sr);tot+=len(a)/sr+p;print(i,round(len(a)/sr,2),end='  ')
print('\nTOTAL',tot)
