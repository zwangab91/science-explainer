import sys,glob;from PIL import Image,ImageDraw
f=sorted(glob.glob(sys.argv[1]));c=int(sys.argv[3]) if len(sys.argv)>3 else 2;w,h=(960,540) if c==2 else (640,360);im=Image.new('RGB',(w*c,h*((len(f)+c-1)//c)))
for i,x in enumerate(f):a=Image.open(x).convert('RGB').resize((w,h));ImageDraw.Draw(a).text((5,5),x[-11:-4],fill=(255,255,0));im.paste(a,(i%c*w,i//c*h))
im.save(sys.argv[2])
