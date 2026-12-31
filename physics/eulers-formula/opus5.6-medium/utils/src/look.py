import sys
from PIL import Image,ImageDraw
a,b,st,c,w=map(int,sys.argv[1:6]);L=list(range(a,b,st));h=w*9//16;o=Image.new('RGB',(c*w,-(-len(L)//c)*h));d=ImageDraw.Draw(o)
for i,n in enumerate(L):
    im=Image.open(f'fr/{n:06d}.jpg');im.draft('RGB',(w,h));o.paste(im.resize((w,h)),(i%c*w,i//c*h));d.text((i%c*w+3,i//c*h+2),f'{n/24:.2f}',fill='lime')
o.save('/tmp/look.jpg',quality=85)
