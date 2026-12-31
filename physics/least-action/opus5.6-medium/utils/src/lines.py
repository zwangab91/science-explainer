"Cuts the recorded narration back into its lines (work/vo/*.wav), sample for sample."
import json,soundfile as sf
from paths import p
a,sr=sf.read(p('audio/narration.flac'),dtype='int16'); i=0
for n,k in json.load(open(p('audio/narration-lines.json'))): sf.write(p('work/vo',n+'.wav'),a[i:i+k],sr,subtype='PCM_16'); i+=k
assert i==len(a)
