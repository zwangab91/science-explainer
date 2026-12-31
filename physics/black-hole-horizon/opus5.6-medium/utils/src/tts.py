import sys,os
from paths import ROOT
from script import L
from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro(ROOT+'/downloads/kokoro-v1.0.onnx',ROOT+'/downloads/voices-v1.0.bin')
v=sys.argv[1];sp=float(sys.argv[2]);ids=sys.argv[3:]
os.makedirs(ROOT+f'/out/voice',exist_ok=True)
tot=0
for i,t,p in L:
    if ids and i not in ids: continue
    a,sr=k.create(t,voice=v,speed=sp,lang='en-us');sf.write(ROOT+f'/out/voice/{i}.wav',a,sr);tot+=len(a)/sr+p;print(i,round(len(a)/sr,2),end='  ')
print('\nTOTAL',tot)
