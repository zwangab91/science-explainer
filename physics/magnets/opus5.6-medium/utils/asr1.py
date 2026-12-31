import sherpa_onnx,soundfile as sf,json,sys,numpy as np
from scipy.signal import resample_poly
d='asr/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(d+'encoder.int8.onnx',d+'decoder.int8.onnx',d+'tokens.txt',num_threads=1)
a,sr=sf.read(sys.argv[1]);a=a.mean(1) if a.ndim>1 else a
for l in [x for x in json.load(open("timing.json"))["lines"] if x["id"]=="m5"]:
    x=resample_poly(a[int((l['start']-.15)*sr):int((l['end']+.25)*sr)],16000,sr).astype('f4');s=r.create_stream();s.accept_waveform(16000,x);r.decode_stream(s);print(l['id'],s.result.text)
