import sys,glob
from PIL import Image,ImageDraw
d,o,c=sys.argv[1],sys.argv[2],int(sys.argv[3]);w=int(sys.argv[4]) if len(sys.argv)>4 else 640
F=sorted(glob.glob(d+'/*.jpg'));h=w*9//16;S=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):
    m=Image.open(f).resize((w,h));ImageDraw.Draw(m).text((6,4),f.split('/')[-1][1:-4],fill='yellow');S.paste(m,(i%c*w,i//c*h))
S.save(o,quality=88)
