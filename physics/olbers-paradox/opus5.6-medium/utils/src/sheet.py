import sys,glob
from PIL import Image,ImageDraw
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=int(sys.argv[3]) if len(sys.argv)>3 else 3;w=1920//n;h=w*9//16;S=Image.new('RGB',(w*n,h*((len(f)+n-1)//n)))
for i,p in enumerate(f):
    im=Image.open(p).resize((w,h),1);ImageDraw.Draw(im).text((6,h-14),p.split('/')[-1][:-4],(255,255,0));S.paste(im,((i%n)*w,(i//n)*h))
S.save(sys.argv[2],quality=88)
