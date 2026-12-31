import sys,numpy as np
from PIL import Image
from main import frame
ts=[float(x) for x in sys.argv[2:]];ims=[Image.fromarray(frame(int(round(t*24)))).resize((800,450)) for t in ts]
o=Image.new('RGB',(2400,450*((len(ims)+2)//3)))
for i,a in enumerate(ims):o.paste(a,(i%3*800,i//3*450))
o.save(sys.argv[1])
