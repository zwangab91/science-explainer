import sys;from film import *
import time
for a in sys.argv[2:]:
    s=time.time();frame(float(a));im=Image.fromarray(read());im.save(f'{sys.argv[1]}_{a}.jpg',quality=90);print(a,round(time.time()-s,2),flush=True)
