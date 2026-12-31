# Writes down what the recorded lines say (Whisper base.en) and prints every line that differs from the script. Needs REMAKE=1 first.
import sys,os,json,re,subprocess,numpy as np
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sherpa_onnx,soundfile as sf
M='models/sherpa-onnx-whisper-base.en';D=M+'/base.en-'
if not os.path.exists(M):
    subprocess.run(['curl','-fL','-o',M+'.tar.bz2','https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2'],check=True);subprocess.run(['sha256sum','-c','-'],input='475bc7052ce299c007f6d5d5407ba8601f819a2867f6eecee510ed17df581542  '+M+'.tar.bz2\n',text=True,check=True);subprocess.run(['tar','xjf',M+'.tar.bz2','-C','models'],check=True)
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',num_threads=4)
n=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
for e,c in json.load(open('vo/cues.json'))['cues'].items():
    a,sr=sf.read(f"vo/{e}.wav",dtype='float32');s=r.create_stream();s.accept_waveform(sr,np.pad(a,(sr//4,sr)));r.decode_stream(s)
    if n(s.result.text)!=n(c[2]): print(e,'|',c[2],'|',s.result.text)
