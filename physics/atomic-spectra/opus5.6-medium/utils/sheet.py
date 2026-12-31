import sys,time
from film import *
ts=[float(x) for x in sys.argv[2:]];o=[]
for t in ts:
    a=time.time();frame(t);o.append(read()[::2,::2].copy());print(t,round(time.time()-a,2),flush=True)
n=2 if len(o)>1 else 1
while len(o)%n:o.append(o[-1]*0)
Image.fromarray(np.concatenate([np.concatenate(o[i:i+n],1) for i in range(0,len(o),n)])).save(sys.argv[1])
