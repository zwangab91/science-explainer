import sys
from scenes import *
k,n,st=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]);os.makedirs('/tmp/pv',exist_ok=True)
ts=np.arange(.3,DUR,st);a=len(ts)*k//n;b=len(ts)*(k+1)//n
for t in ts[a:b]:Image.fromarray(frame(t)).resize((640,360)).save('/tmp/pv/%07.2f.png'%t)
