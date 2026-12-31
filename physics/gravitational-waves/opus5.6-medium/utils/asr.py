import sherpa_onnx,soundfile as sf,glob,json
D='/tmp/gw/dl/w/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
import re
n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
for e in json.load(open('tl.json')):
    a,sr=sf.read(f"/tmp/gw/vo/{e['id']}.wav",dtype='float32'); s=r.create_stream(); s.accept_waveform(sr,a); r.decode_stream(s)
    if n(s.result.text)!=n(e['text']): print(e['id'],'|',e['text'],'|',s.result.text)
from kokoro_onnx.tokenizer import Tokenizer
t=Tokenizer(); print(t.phonemize("And now, you can read it. Closer. The same wiggle. two black holes have just collided",'en-us'))
