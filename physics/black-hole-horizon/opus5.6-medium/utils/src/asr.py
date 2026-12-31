import sherpa_onnx as s,soundfile as sf,numpy as np,glob,sys
from paths import ROOT
from tl import *
from scipy.signal import resample_poly
d=ROOT+'/downloads/whisper/sherpa-onnx-whisper-base.en/base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
m,_=sf.read(ROOT+'/out/mix.wav');m=m.mean(1)
import re
n=lambda x:re.sub(r'[^a-z ]','',x.lower().replace('-',' ')).split()
for k,t in S.items():
    x=resample_poly(m[int((t-.1)*48000):int((t+dur[k]+.2)*48000)],1,3).astype(np.float32);q=r.create_stream();q.accept_waveform(16000,x);r.decode_stream(q);h=q.result.text
    if n(h)!=n(text[k]):print(k,'|',text[k],'|',h)
