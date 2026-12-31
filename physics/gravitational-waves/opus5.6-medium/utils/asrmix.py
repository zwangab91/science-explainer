import sherpa_onnx,soundfile as sf,re,json
from scipy.signal import resample_poly
D='/tmp/gw/dl/w/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
a,sr=sf.read('/tmp/gw/norm.wav',dtype='float32'); a=resample_poly(a.mean(1),1,3).astype('float32')
for i,j in ((0,11),(20,31),(49,62),(103,116),(120,138),(143,160),(178,192),(192,205),(214,223),(222,236)):
    s=r.create_stream(); s.accept_waveform(16000,a[i*16000:j*16000]); r.decode_stream(s); print(i,j,s.result.text)
