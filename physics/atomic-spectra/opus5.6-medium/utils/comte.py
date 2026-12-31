import json,numpy as np,soundfile as sf,re,sherpa_onnx
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
k=Kokoro("/tmp/kok/kokoro-v1.0.onnx","/tmp/kok/voices-v1.0.bin");C=[c for c in json.load(open('cues.json'))['cues'] if 'Comte' in c['text']]
d='/tmp/kok/sherpa-onnx-whisper-base.en/base.en-';r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',num_threads=2)
for p in ('kˈɔːmt','kˈɔːnt','kˈoʊmt','kˈɑːmt','kˈOmt'):
    for c in C:
        a,_=k.create(c['ph'].replace('kˈOnt',p),voice='af_heart',speed=.98,is_phonemes=True);nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
        np.save(f"cache/comte_{p}_{c['id']}.npy",a);st=r.create_stream();st.accept_waveform(16000,resample_poly(a,2,3).astype('f4'));r.decode_stream(st);print(p,c['id'],round(c['t1']-c['t0'],2),round(len(a)/24000,2),st.result.text)
