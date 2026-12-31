import sherpa_onnx as s,soundfile as sf,numpy as np,re
from scipy.signal import resample_poly
from script import L
R='/home/user/ns/';d=R+'dl/sherpa-onnx-whisper-base.en/base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=4)
n=lambda x:re.sub(r'[^a-z ]','',x.lower().replace('-',' ')).split()
for k,t,_ in L:
    m,_=sf.read(R+f'vo/{k}.wav');x=resample_poly(np.pad(m,4000),2,3).astype(np.float32);q=r.create_stream();q.accept_waveform(16000,x);r.decode_stream(q)
    if n(q.result.text)!=n(t):print(k,'|',t,'|',q.result.text)
