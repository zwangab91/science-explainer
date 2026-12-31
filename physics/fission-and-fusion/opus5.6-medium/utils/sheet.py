import sys;from eng import *;import film
a,b,st=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]);T=np.arange(a,min(b,DUR),st);c=4;w=480;S=Image.new('RGB',(w*c,270*(-(-len(T)//c))))
for k,t in enumerate(T): film.frame(t);S.paste(Image.fromarray(read()).resize((w,270),Image.LANCZOS),((k%c)*w,(k//c)*270))
S.save(sys.argv[4],quality=88)
