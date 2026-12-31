import sys,film,time
from PIL import Image,ImageDraw
ts=[float(x) for x in sys.argv[2:]];n=4;w=480
A=Image.new('RGB',(w*n,270*((len(ts)+n-1)//n)))
for i,t in enumerate(ts):
    z=time.time();im=Image.fromarray(film.frame(t));im=im.resize((w,270),3);ImageDraw.Draw(im).text((4,4),f'{t:.1f}',fill=(255,255,0));A.paste(im,(w*(i%n),270*(i//n)))
A.save(sys.argv[1])
