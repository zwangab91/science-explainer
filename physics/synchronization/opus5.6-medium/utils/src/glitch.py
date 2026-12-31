from PIL import Image;import numpy as np,os
from concurrent.futures import ThreadPoolExecutor as P
def g(i):
    f=f'fr/{i:06d}.jpg'
    if not os.path.exists(f):return None
    im=Image.open(f);im.draft('L',(480,270));return np.asarray(im.convert('L').resize((64,36),Image.BOX),np.float32)
import json;N=round(json.load(open('web/timeline.json'))['dur']*24)
F=list(P(4).map(g,range(N)));print('missing',sum(f is None for f in F))
for i in range(1,N-1):
    a,b,c=F[i-1],F[i],F[i+1]
    if a is None or b is None or c is None:continue
    d1,d2,d3=b-a,b-c,abs(a-c);s=np.where(np.sign(d1)==np.sign(d2),np.minimum(abs(d1),abs(d2)),0)-1.5*d3
    if s.max()>9:y,x=divmod(int(s.argmax()),64);print(i,round(i/24,2),(x*30,y*30),round(float(s.max()),1),int((s>9).sum()))
