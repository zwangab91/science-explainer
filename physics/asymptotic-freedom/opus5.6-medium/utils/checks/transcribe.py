# Optional check: writes down what a speech recogniser hears in the finished sound, line by line. Run from src/: ../venv/bin/python ../checks/transcribe.py
# Needs: venv/bin/pip install sherpa-onnx==2.0.4, and sherpa-onnx-whisper-base.en.tar.bz2 from https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models unpacked in models/asr/
import sherpa_onnx,soundfile as sf,json,numpy as np
from scipy.signal import resample_poly
d='../models/asr/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
x,_=sf.read('audio/final2.wav');x=x[int(3.2*48000):];x=resample_poly(x.mean(1),1,2);c=json.load(open('web/cues.json'))
for k,(a,b,t) in c.items():
    if k=='END':continue
    s=r.create_stream();s.accept_waveform(16000,resample_poly(x[int(max(0,a-.2)*24000):int((b+.2)*24000)],2,3).astype('f4'));r.decode_stream(s);print(k,s.result.text)
