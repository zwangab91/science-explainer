import sys
from PIL import Image
P=sys.argv[2:];n=int(sys.argv[1]);w=1440//n;h=w*9//16;b=Image.new('RGB',(1440,h*((len(P)+n-1)//n)))
for i,p in enumerate(P):b.paste(Image.open(f'st/t{float(p):06.2f}.jpg').resize((w,h)),(i%n*w,i//n*h))
b.save('k.jpg')
