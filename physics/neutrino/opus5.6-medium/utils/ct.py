from PIL import Image,ImageDraw
import sys,glob
a,b,st,o=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
f=[i for i in range(a,b,st)];c=10;W,H=240,135;im=Image.new('RGB',(W*c,H*(-(-len(f)//c))))
for k,i in enumerate(f):
    x=Image.open(f'pv/{i:06d}.jpg').resize((W,H));ImageDraw.Draw(x).text((3,3),f'{i/4:.1f}',fill='yellow');im.paste(x,(k%c*W,k//c*H))
im.save(o,quality=88)
