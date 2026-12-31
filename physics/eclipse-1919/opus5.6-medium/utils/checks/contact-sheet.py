import sys,glob
from PIL import Image,ImageDraw
d,o=sys.argv[1:3];n=int(sys.argv[3]) if len(sys.argv)>3 else 3;f=sorted(glob.glob(d+'/t*.jpg'));w=1920//n;h=w*9//16
I=Image.new('RGB',(w*n,h*-(-len(f)//n)))
for i,x in enumerate(f):
    im=Image.open(x).resize((w,h));ImageDraw.Draw(im).text((4,2),x.split('/')[-1][1:-4],fill='yellow');I.paste(im,(i%n*w,i//n*h))
I.save(o,quality=88)
