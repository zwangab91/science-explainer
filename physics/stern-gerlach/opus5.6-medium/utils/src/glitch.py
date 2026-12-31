from PIL import Image;import numpy as np
from concurrent.futures import ThreadPoolExecutor as P
def g(i):
    im=Image.open(f'../build/frames/{i:06d}.jpg');im.draft('L',(480,270));return np.asarray(im.convert('L').resize((64,36),Image.BOX),np.float32)
F=np.array(list(P(4).map(g,range(7149))))
d1=F[1:-1]-F[:-2];d2=F[1:-1]-F[2:];d3=abs(F[:-2]-F[2:])
s=np.where(np.sign(d1)==np.sign(d2),np.minimum(abs(d1),abs(d2)),0)-1.5*d3
for i in np.where(s.reshape(len(s),-1).max(1)>9)[0]:
    y,x=divmod(int(s[i].argmax()),64);print(i+1,round((i+1)/30,2),(x*30,y*30),round(float(s[i].max()),1),int((s[i]>9).sum()))
