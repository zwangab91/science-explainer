import sys,time;import film;from film import *
from PIL import Image
o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ts=[float(x) for x in sys.argv[4:]];h=w*9//16;S=Image.new('RGB',(w*c,h*((len(ts)+c-1)//c)))
for i,t in enumerate(ts):
    a=time.time();film.frame(t);S.paste(Image.fromarray(read()).resize((w,h),3),(i%c*w,i//c*h));print(t,round(time.time()-a,2),end=' | ')
S.save(o,quality=90)
