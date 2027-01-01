# Listens to a sound file with the open Whisper model and prints what it hears, line by line.
# Needs: pip install sherpa-onnx==2.0.4, and https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2
# unpacked in models/. Run from src/: ../venv/bin/python ../checks/check-voice.py audio/vo.wav
import sherpa_onnx,soundfile as sf,json,glob,sys
from scipy.signal import resample_poly
d='../models/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=4)
w,s=sf.read(sys.argv[1]);w=w.mean(1) if w.ndim>1 else w
C=json.load(open('cues.json'))['cues'];g={}
for c in C:g.setdefault(c['id'],[]).append(c)
for id,cs in g.items():
    a=w[int((cs[0]['t0']-.1)*s):int((cs[-1]['t1']+.1)*s)];a=resample_poly(a,16000,s).astype('float32')
    st=r.create_stream();st.accept_waveform(16000,a);r.decode_stream(st);print(id,st.result.text)
