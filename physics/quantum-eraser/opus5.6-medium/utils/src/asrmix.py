import sherpa_onnx,soundfile as sf,json,re,numpy as np
from scipy.signal import resample_poly
D='../models/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
a,_=sf.read('cache/mix.wav',dtype='float32');a=resample_poly(a.mean(1),1,3).astype('float32');n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
for k,(s,e,x) in json.load(open('web/cues.json'))['cues'].items():
    q=r.create_stream();q.accept_waveform(16000,a[int((s-.2)*16000):int((e+.3)*16000)]);r.decode_stream(q);t=q.result.text
    if len(set(n(x))-set(n(t)))>1: print(k,'|',x,'|',t)
