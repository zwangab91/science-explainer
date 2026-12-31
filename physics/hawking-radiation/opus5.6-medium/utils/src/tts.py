import sys,os,re
from paths import ROOT
from script import L
from kokoro_onnx import Kokoro
import soundfile as sf
k=Kokoro(ROOT+'/downloads/kokoro-v1.0.onnx',ROOT+'/downloads/voices-v1.0.bin');O=ROOT+'/out/voice/';os.makedirs(O,exist_ok=True);tot=0
for i,t,p in L:
    if sys.argv[1:] and i not in sys.argv[1:]:continue
    t=t.replace('1974','nineteen seventy-four').replace('2019','twenty nineteen');a,sr=k.create(t,voice='af_heart',speed=.98,lang='en-us');sf.write(O+i+'.wav',a,sr);tot+=len(a)/sr+p;print(i,round(len(a)/sr,2),end=' ')
print('TOTAL',tot)
