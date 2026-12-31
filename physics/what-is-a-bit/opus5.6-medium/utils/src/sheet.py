import sys;from PIL import Image,ImageDraw
o,c,*f=sys.argv[1:];c=int(c);w=1920//c;h=w*9//16;I=Image.new('RGB',(w*c,h*(-(-len(f)//c))))
for i,p in enumerate(f):
    im=Image.open(p).convert('RGB').resize((w,h),3);ImageDraw.Draw(im).text((4,2),p.split('_')[-1][:-4],fill=(255,255,0));I.paste(im,(i%c*w,i//c*h))
I.save(o,quality=90)
