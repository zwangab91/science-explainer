# Records the narration line by line and lays the lines on the time axis: vo/<line>.wav, vo/all.wav, vo/cues.json
# With line names as arguments it only records those lines into vo/, and compares them with the recorded narration.
import root,sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import L
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin');only=sys.argv[1:]
# Line b3 was recorded again after a correction and set into the finished track at its old start time.
# All later lines stayed where they were, so on the time axis b3 still takes the length of its first recording.
B3_SLOT=248612
def say(txt):
    a,sr=k.create(txt,voice='af_heart',speed=.95,lang='en-us');a=np.asarray(a).squeeze()
    nz=np.where(np.abs(a)>.004)[0];a=a[max(0,nz[0]-400):nz[-1]+1800];a[-600:]*=np.linspace(1,0,600);return a,sr
if only:
    cues=json.load(open('src/cues.json'))['cues'];A,_=sf.read('audio/narration.flac',dtype='int16')
    for i,txt,p in L:
        if i not in only: continue
        a,sr=say(txt);sf.write(f'vo/{i}.wav',a,sr);b,_=sf.read(f'vo/{i}.wav',dtype='int16');s=round(cues[i][0]*sr)
        best=min((int(np.abs(A[q:q+len(b)].astype(int)-b).max()),q) for q in range(s-13,s+14))
        print(i,'length',len(b)/sr,'s, largest difference from the recorded narration:',best[0],'of 32768')
    sys.exit()
t=5.0;cues={};parts=[]
for i,txt,p in L:
    a,sr=say(txt);n=B3_SLOT if i=='b3' else len(a)
    sf.write(f'vo/{i}.wav',a,sr);cues[i]=(round(t,3),round(t+len(a)/sr,3),txt)
    parts.append((round(t,3) if i=='b3' else t,a));t+=n/sr+p
out=np.zeros(int(t*sr)+sr,np.float32)
for s,a in parts: j=int(s*sr);out[j:j+len(a)]+=a
sf.write('vo/all.wav',out,sr);json.dump(dict(total=t,cues=cues),open('vo/cues.json','w'),indent=0)
for i,c in cues.items(): print(i,c[0],c[1])
print('total',t)
