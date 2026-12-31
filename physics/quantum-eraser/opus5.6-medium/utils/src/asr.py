import sherpa_onnx,soundfile as sf,json,re
D='../models/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=4)
n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
for e,c in json.load(open('web/cues.json'))['cues'].items():
    a,sr=sf.read(f"vo/{e}.wav",dtype='float32');s=r.create_stream();s.accept_waveform(sr,a);r.decode_stream(s)
    if n(s.result.text)!=n(c[2]): print(e,'|',c[2],'|',s.result.text)
