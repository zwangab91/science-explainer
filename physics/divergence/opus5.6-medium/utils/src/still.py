import sys,time
from film import *
for a in sys.argv[2:]:
    z=time.time(); toimg(render(frame(float(a)),int(float(a)*24))).save(f'out/{sys.argv[1]}_{float(a):07.2f}.png'); print(a,round(time.time()-z,2),flush=True)
