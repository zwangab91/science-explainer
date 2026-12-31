import sys,glob;from PIL import Image,ImageDraw
d,a,b,s,fps,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
I=range(int(a*fps),int(b*fps),s);c=6;O=Image.new('RGB',(1920,180*(-(-len(I)//c))))
for n,i in enumerate(I):
    im=Image.open(f'{d}/{i:06d}.jpg').resize((320,180));ImageDraw.Draw(im).text((3,3),'%.1f'%(i/fps),fill=(255,255,0));O.paste(im,(n%c*320,n//c*180))
O.save(o,quality=88)
