import sys,glob;from PIL import Image,ImageDraw
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=int(sys.argv[3]) if len(sys.argv)>3 else 4;w=1920//c;h=w*9//16;s=Image.new('RGB',(w*c,h*-(-len(f)//c)))
for i,p in enumerate(f):
    im=Image.open(p).resize((w,h),Image.LANCZOS);ImageDraw.Draw(im).text((6,4),p[-11:-4],fill=(255,255,0));s.paste(im,(i%c*w,i//c*h))
s.save(sys.argv[2],quality=88)
