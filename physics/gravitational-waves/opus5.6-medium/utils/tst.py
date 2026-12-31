import sys,importlib,time; m=importlib.import_module(sys.argv[1]); from eng import *
ims=[]
for a in sys.argv[2:]:
    n,t=a.split('@'); t=float(t); s=time.time(); y=getattr(m,'shot'+n)(t,int(t*24)); print(a,round(time.time()-s,2)); ims.append(cv2.resize(y,(800,450),interpolation=cv2.INTER_AREA))
while len(ims)%2: ims.append(ims[0]*0)
g=np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]); cv2.imwrite('/tmp/gw/t.jpg',(g[...,::-1]*255).astype(np.uint8),[1,88])
