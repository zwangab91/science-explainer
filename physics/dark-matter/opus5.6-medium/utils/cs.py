import sys;from PIL import Image,ImageDraw
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];I=Image.new('RGB',(8*320,-(-(b-a)//8)*180))
import os
for i,n in enumerate(range(a,b)):
    p=f'pv/full/{n:03d}.png'
    if os.path.exists(p): x=Image.open(p).resize((320,180),1);ImageDraw.Draw(x).text((4,4),f'{n*.8:.1f}',fill=(255,255,0));I.paste(x,(i%8*320,i//8*180))
I.save(o)
