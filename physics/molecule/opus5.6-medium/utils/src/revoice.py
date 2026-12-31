# revoice.py ID : re-speak one line in place, keeping every other line and cue where it was
import sys,json,numpy as np,soundfile as sf; sys.path.insert(0,'src')
from kokoro_onnx import Kokoro; from script import LINES
ID=sys.argv[1]; V='af_heart'; k=Kokoro('audio/kokoro-v1.0.onnx','audio/voices-v1.0.bin')
s,sr=k.create(dict((l[0],l[1]) for l in LINES)[ID],voice=V,speed=.92,lang='en-us'); a=np.where(abs(s)>.01)[0]; s=s[max(0,a[0]-600):a[-1]+2400]
C=json.load(open('audio/cues_v1.json')); x,_=sf.read('audio/voice_v1.wav',dtype='float32'); i=[c[0] for c in C['cues']].index(ID); t0=C['cues'][i][1]; t1=C['cues'][i+1][1]
print(C['cues'][i],'new end',t0+len(s)/sr,'next',t1); assert t0+len(s)/sr<t1-.25
x[int((t0-.02)*sr):int((t1-.02)*sr)]=0; j=int(t0*sr); x[j:j+len(s)]=s; C['cues'][i][2]=round(t0+len(s)/sr,3)
sf.write('audio/voice_af_heart.wav',x,sr); json.dump(C,open('audio/cues.json','w'))
