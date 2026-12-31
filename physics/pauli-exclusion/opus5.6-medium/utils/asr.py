import sherpa_onnx,soundfile as sf,sys,glob,numpy as np
from scipy.signal import resample_poly
from script import L
d=glob.glob('tts/sherpa*')[0]+'/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=4)
for i,t,_ in L:
    if len(sys.argv)>1 and i not in sys.argv: continue
    x,sr=sf.read(f'vo/{i}.wav');x=resample_poly(x,2,3).astype(np.float32);s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s);print(i,s.result.text)
