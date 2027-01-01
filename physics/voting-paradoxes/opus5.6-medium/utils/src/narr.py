import sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from script import L
from kokoro_onnx import Kokoro
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k=Kokoro(os.environ.get("KOK","/tmp/kok")+"/kokoro-v1.0.onnx",os.environ.get("KOK","/tmp/kok")+"/voices-v1.0.bin")
os.makedirs(R+"/audio/lines",exist_ok=True)
i,n=int(sys.argv[1]),int(sys.argv[2]); only=sys.argv[3:]
for id,g,t in L[i::n]:
    if only and id not in only: continue
    a,sr=k.create(t,voice="af_heart",speed=0.95,lang="en-us")
    nz=np.where(np.abs(a)>0.012)[0]; a=a[max(0,nz[0]-700):nz[-1]+2400]
    sf.write(f"{R}/audio/lines/{id}.wav",a,sr); print(id,round(len(a)/sr,2),flush=True)
