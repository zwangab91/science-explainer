# Records the two sentences that contain "Comte" again, with a clearer pronunciation. patch_vo.py lays them over the narration.
import json,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("../models/kokoro-v1.0.onnx","../models/voices-v1.0.bin")
for c in json.load(open('cues.json'))['cues']:
    if 'Comte' in c['text']:
        a,_=k.create(c['ph'].replace('kˈOnt','kˈɔːmt'),voice='af_heart',speed=.98,is_phonemes=True);nz=np.where(abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
        np.save(f"cache/comte_{c['id']}.npy",a)
