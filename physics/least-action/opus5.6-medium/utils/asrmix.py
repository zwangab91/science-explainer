import sherpa_onnx,soundfile as sf,json,re
from scipy.signal import resample_poly
D='/tmp/la/dl/sherpa-onnx-whisper-base.en/base.en-'; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
a,sr=sf.read('/tmp/la/norm.wav',dtype='float32'); a=resample_poly(a.mean(1),1,3).astype('float32'); n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split(); bad=0
for e in json.load(open('/tmp/la/src/tl.json')):
    s=r.create_stream(); s.accept_waveform(16000,a[int((e['t0']-.15)*16000):int((e['t1']+.2)*16000)]); r.decode_stream(s); t=re.sub(r'[\[\(].*','',s.result.text)
    if n(t)!=n(e['text']): print(e['id'],'|',e['text'],'|',t)
