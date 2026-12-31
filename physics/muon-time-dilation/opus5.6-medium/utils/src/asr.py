# Optional check: python asr.py audio/vo.wav  lists every place where a speech recogniser hears other words than the script.
import sherpa_onnx,soundfile as sf,json,re,sys,difflib
from scipy.signal import resample_poly
d='../models/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=4)
a,sr=sf.read(sys.argv[1],dtype='float32');a=a if a.ndim==1 else a.mean(1)
n=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower()).split()
G={}
for c in json.load(open('cues.json'))['cues']:
    G.setdefault(c['id'],[]).append(c)
for id,c in G.items():
    s=r.create_stream();s.accept_waveform(sr,a[int((c[0]['t0']-.15)*sr):int((c[-1]['t1']+.15)*sr)]);r.decode_stream(s)
    x=n(' '.join(q['text'] for q in c));y=n(s.result.text)
    if x!=y:print(id,[(' '.join(x[i:j]),' '.join(y[k:m])) for o,i,j,k,m in difflib.SequenceMatcher(None,x,y).get_opcodes() if o!='equal'])
