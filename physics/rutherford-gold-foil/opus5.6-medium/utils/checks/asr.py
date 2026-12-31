# Optional: writes down what a speech recogniser hears and prints differences from the script.
# Needs pip package sherpa_onnx==2.0.4 and https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 unpacked in models/asr
# python checks/asr.py /full/path/to/sound.wav
import os;os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # run from the package folder
import sherpa_onnx,soundfile as sf,json,sys,re,difflib
d='models/asr/sherpa-onnx-whisper-base.en/base.en-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=4)
a,sr=sf.read(sys.argv[1],dtype='float32');a=a if a.ndim==1 else a.mean(1)
n=lambda s:re.sub(r"[^a-z0-9' ]",' ',s.lower()).split()
for l in json.load(open('src/timeline.json'))['lines']:
    s=r.create_stream();s.accept_waveform(sr,a[int((l['t0']-.15)*sr):int((l['t1']+.15)*sr)]);r.decode_stream(s);x=n(l['text']);y=n(s.result.text)
    if x!=y:print(l['i'],[(' '.join(x[i:j]),' '.join(y[k:m])) for o,i,j,k,m in difflib.SequenceMatcher(None,x,y).get_opcodes() if o!='equal'])
