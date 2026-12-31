import sys,film,time
from PIL import Image
ts=[float(a) for a in sys.argv[2:]];n=len(ts);c=3;r=(n+c-1)//c;im=Image.new('RGB',(c*640,r*360));z=time.time()
for i,t in enumerate(ts): 
    f=Image.fromarray(film.frame(t));f.save(f'out/s_{t:07.2f}.png');im.paste(f.resize((640,360),3),((i%c)*640,(i//c)*360))
print('s/frame',(time.time()-z)/n);im.save(sys.argv[1])
