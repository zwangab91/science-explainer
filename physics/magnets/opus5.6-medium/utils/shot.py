import sys,importlib,time
from PIL import Image
m=importlib.import_module(sys.argv[1]);fn=getattr(m,sys.argv[2]);ims=[]
for t in sys.argv[4:]:
    t0=time.time();ims.append(Image.fromarray(fn(float(t))));print(t,round(time.time()-t0,2),flush=True)
w=960 if len(ims)>1 else 1920;h=w*9//16;c=2 if len(ims)>1 else 1
S=Image.new('RGB',(w*c,h*((len(ims)+c-1)//c)))
for i,a in enumerate(ims):S.paste(a.resize((w,h),3),((i%c)*w,(i//c)*h))
S.save(sys.argv[3],quality=90)
