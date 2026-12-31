# lays the re-recorded "Comte" sentences over vo.wav at their original start times
import json,numpy as np,soundfile as sf
w,s=sf.read('audio/vo.wav')
for c in json.load(open('cues.json'))['cues']:
    if 'Comte' in c['text']:
        a=np.load(f"cache/comte_kˈɔːmt_{c['id']}.npy");i=int(c['t0']*s);w[i-200:int(c['t1']*s)+200]=0;w[i:i+len(a)]=a
sf.write('audio/vo.wav',w,s)
