import sys,time;from eng import *;import film
from PIL import Image
o=sys.argv[1];sc=float(sys.argv[2]);cols=int(sys.argv[3]);T=[float(x) for x in sys.argv[4:]];I=[]
for t in T:
    a=time.time();film.frame(t);im=Image.fromarray(read());I.append(im.resize((int(W*sc),int(H*sc)),Image.LANCZOS));print(t,round(time.time()-a,2),flush=True)
w,h=I[0].size;S=Image.new('RGB',(w*cols,h*((len(I)+cols-1)//cols)))
for i,m in enumerate(I): S.paste(m,(i%cols*w,i//cols*h))
S.save(o,quality=92)
