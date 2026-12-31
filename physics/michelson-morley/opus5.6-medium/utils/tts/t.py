import soundfile as sf, time
from kokoro_onnx import Kokoro
k=Kokoro("../dl/kokoro-v1.0.onnx","../dl/voices-v1.0.bin")
print(k.get_voices()[:30])
t="Right now, you are moving at thirty kilometers per second. You don't feel a thing. But in 1887, two scientists were sure they could catch it happening."
for v in ["am_michael","bm_george","af_heart","am_fenrir","bm_fable"]:
    s=time.time();a,sr=k.create(t,voice=v,speed=0.95);sf.write(f"s_{v}.wav",a,sr);print(v,len(a)/sr,time.time()-s,abs(a).max())
