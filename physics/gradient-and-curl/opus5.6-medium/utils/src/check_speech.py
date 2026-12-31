import sherpa_onnx,soundfile as sf,re,json
from scipy.signal import resample_poly
from script import LINES
T=json.load(open('timing.json')); d='../models/sherpa-onnx-whisper-base.en/'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base.en-encoder.int8.onnx',decoder=d+'base.en-decoder.int8.onnx',tokens=d+'base.en-tokens.txt',num_threads=2)
n=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\[.*?\]','',s.lower()).replace('-',' ')).split()
m,_=sf.read('mix.wav',dtype='float32'); m=resample_poly(m.mean(1),1,3)
for i,t,p in LINES:
    a=m[int((T[i][0]-.15)*16000):int((T[i][1]+.2)*16000)]; s=r.create_stream(); s.accept_waveform(16000,a); r.decode_stream(s)
    if n(s.result.text)!=n(t): print(i,s.result.text)
print('done')
