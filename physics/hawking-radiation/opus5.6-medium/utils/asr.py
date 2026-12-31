import sherpa_onnx as s,soundfile as sf,numpy as np,re,sys
sys.path.insert(0,'/home/user/hr/src')
from script import L
from scipy.signal import resample_poly
import glob
d=glob.glob('/home/user/hr/dl/whisper/*/')[0]+'base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
n=lambda x:re.sub(r'[^a-z0-9 ]','',x.lower().replace('-',' ')).split()
for i,t,_ in L:
    x,sr=sf.read(f'/home/user/hr/out/vo/{i}.wav');x=resample_poly(np.pad(x,4000),2,3).astype(np.float32);q=r.create_stream();q.accept_waveform(16000,x);r.decode_stream(q);h=q.result.text
    if n(h)!=n(t):print(i,'|',t,'|',h)
