import sys,time;from eng import *
import film
from PIL import Image
S=float(sys.argv[3]) if len(sys.argv)>3 else .5;ims=[]
for t in map(float,sys.argv[2].split(',')):
    s=time.time();film.frame(t);im=Image.fromarray(read());ims.append(im.resize((int(W*S),int(H*S)),3));print(t,round(time.time()-s,2),end=' ')
n=2 if len(ims)>1 else 1;w,h=ims[0].size;o=Image.new('RGB',(w*n,h*((len(ims)+n-1)//n)))
for i,m in enumerate(ims): o.paste(m,((i%n)*w,(i//n)*h))
o.save(sys.argv[1],quality=90)
