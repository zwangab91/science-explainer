import sys;from eng import *;import film
ts=[float(x) for x in sys.argv[2:]];w=640;n=len(ts);c=3;S=Image.new('RGB',(w*c,360*((n+c-1)//c)))
import time
for i,t in enumerate(ts):
    a=time.time();film.frame(t);im=Image.fromarray(read());im.save(f'/tmp/f_{t:.1f}.png') if n<4 else 0;print(t,round(time.time()-a,2));S.paste(im.resize((w,360),Image.LANCZOS),((i%c)*w,(i//c)*360))
S.save(sys.argv[1],quality=90)
