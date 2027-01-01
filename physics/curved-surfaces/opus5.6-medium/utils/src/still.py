import sys,time
from scenes import *
for x in sys.argv[2:]:
    t=eval(x);t0=time.time();Image.fromarray(frame(t)).resize((960,540)).save(sys.argv[1]+'_%07.2f.png'%t);print(round(t,2),'%.1fs'%(time.time()-t0),flush=True)
