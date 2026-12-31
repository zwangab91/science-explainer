import sys;from eng import *;import film,time
ts=[float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else list(np.arange(float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])))
c=4;w=480;S=Image.new('RGB',(w*c,270*(-(-len(ts)//c))));T=time.time()
for k,t in enumerate(ts):
    if t<DUR: film.frame(t);im=Image.fromarray(read()).resize((w,270),Image.LANCZOS);ImageDraw.Draw(im).text((4,2),f'{t:.1f}',fill=(255,255,255));S.paste(im,((k%c)*w,(k//c)*270))
S.save(sys.argv[1],quality=88);print(len(ts),time.time()-T)
