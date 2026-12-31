import sys,time,math
t0=time.time()
from scenes import *
print('load',time.time()-t0); ts=[float(x) for x in sys.argv[2:]]; ims=[]
for t in ts:
    a=time.time(); im=toimg(render(frame(t),int(t*30))); ims.append(im); print(t,round(time.time()-a,2),flush=True)
c=min(3,len(ims)); r=math.ceil(len(ims)/c); w=int(os.environ.get('TW',640)); h=w*9//16; S_=Image.new('RGB',(c*w,r*h))
for i,im in enumerate(ims): S_.paste(im.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h))
S_.save(sys.argv[1])
