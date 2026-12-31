import sys;from PIL import Image
f=sys.argv[2:];n=len(f);c=2 if n<=4 else 3;w=1920//c;h=w*9//16;I=Image.new('RGB',(1920,h*((n+c-1)//c)))
for i,x in enumerate(f): I.paste(Image.open(x).resize((w,h)),(i%c*w,i//c*h))
I.save(sys.argv[1])
