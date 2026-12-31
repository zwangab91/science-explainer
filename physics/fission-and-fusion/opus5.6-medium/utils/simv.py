import json;json.dump(dict(dur=10,cues=[]),open('cues.json','w')) if 0 else None
from core import *
import sys
Z=np.load('cache/fis.npz');T=Z['fis'];pr=Z['pr'];S=Image.new('RGB',(1920,1080))
for i,f in enumerate([0,13,40,80,100,115,125,134,140,146,150,160,190,230,300,400]):
    begin();c=Cam((26,3,0),(0,0,0),35);balls(c,T[f],.62,np.where(pr[:,None],PR,NE));finish();S.paste(Image.fromarray(read()).resize((480,270)),(i%4*480,i//4*270))
S.save('/tmp/sim.jpg')
