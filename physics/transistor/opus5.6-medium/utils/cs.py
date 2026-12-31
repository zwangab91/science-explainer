import sys,glob,os
from PIL import Image,ImageDraw
d,a,b,st,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5];F=[]
t=a
while t<b:
    p=f'{d}/{round(t*4):06d}.jpg'
    if os.path.exists(p):F.append((t,p))
    t+=st
im=Image.new('RGB',(5*384,216*(-(-len(F)//5))))
for i,(t,p) in enumerate(F):
    q=Image.open(p).resize((384,216));ImageDraw.Draw(q).text((4,4),f'{t:.1f}',fill=(255,255,0));im.paste(q,((i%5)*384,i//5*216))
im.save(out,quality=82)
