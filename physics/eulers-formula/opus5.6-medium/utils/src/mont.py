import sys,glob
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=int(sys.argv[3]);w=int(sys.argv[4]);h=w*9//16;o=Image.new('RGB',(c*w,-(-len(F)//c)*h));d=ImageDraw.Draw(o)
for i,f in enumerate(F):o.paste(Image.open(f).resize((w,h),Image.LANCZOS),(i%c*w,i//c*h));d.text((i%c*w+4,i//c*h+2),f.split('/')[-1][1:-4],fill='lime')
o.save(sys.argv[2],quality=88)
