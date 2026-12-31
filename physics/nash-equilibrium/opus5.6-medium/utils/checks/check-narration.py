import sherpa_onnx as s,soundfile as sf,json,numpy as np,sys
from scipy.signal import resample_poly
d='../models/sherpa-onnx-whisper-base.en/base.en-'
r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=1)
a,sr=sf.read(sys.argv[1]);a=a.mean(1) if a.ndim>1 else a;a=resample_poly(a,16000,sr).astype(np.float32)
T=[c for c in json.load(open('../src/timing.json'))['cues'] if c['text']]
import re;n=lambda x:re.sub(r'[^a-z0-9 ]','',x.lower())
for c in T:
    q=r.create_stream();q.accept_waveform(16000,a[int((c['s']-.1)*16000):int((c['e']+.25)*16000)]);r.decode_stream(q);t=q.result.text.strip()
    if n(t)!=n(c['text']):print(c['id'],'|',t)
