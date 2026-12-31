import glob,sys
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));n=int(sys.argv[3]);w=int(sys.argv[4]);h=w*9//16
S=Image.new('RGB',(n*w,-(-len(F)//n)*h));d=ImageDraw.Draw(S)
for i,f in enumerate(F):S.paste(Image.open(f).resize((w,h),3),(i%n*w,i//n*h));d.text((i%n*w+4,i//n*h+4),f.split('/')[-1][:-4],fill=(255,255,0))
S.save(sys.argv[2],quality=88)
