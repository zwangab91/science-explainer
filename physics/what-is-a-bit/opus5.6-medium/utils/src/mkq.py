import json;from tl import *
TL.update(Q=Q,CUT=CUT,half=T('g1',2)+.95);json.dump(TL,open('web/timeline.json','w'))
