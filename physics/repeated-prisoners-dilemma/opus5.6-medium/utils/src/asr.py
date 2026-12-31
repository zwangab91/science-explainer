import sherpa_onnx,soundfile as sf,json,numpy as np
from scipy.signal import resample_poly
d='models/sherpa-onnx-whisper-base.en/base.en';r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'-encoder.int8.onnx',decoder=d+'-decoder.int8.onnx',tokens=d+'-tokens.txt',num_threads=4)
v,sr=sf.read('out/vo.wav');T=json.load(open('web/timeline.json'))['lines']
for l in T:
    a=resample_poly(v[int(l['t0']*sr):int(l['t1']*sr)],2,3).astype(np.float32);s=r.create_stream();s.accept_waveform(16000,np.pad(a,8000));r.decode_stream(s);print(l['i'],s.result.text)
