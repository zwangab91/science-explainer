from kokoro_onnx import Kokoro; import soundfile as sf, sys, time
k=Kokoro('dl/kokoro-v1.0.onnx','dl/voices-v1.0.bin')
print([v for v in k.get_voices() if v[0] in 'ab'])
t=time.time()
s,r=k.create("Close your eyes. While they're shut, I'm going to do something to this snowflake.",voice='bm_george',speed=0.95,lang='en-gb'); sf.write('audio/t.wav',s,r); print(len(s)/r,time.time()-t)
