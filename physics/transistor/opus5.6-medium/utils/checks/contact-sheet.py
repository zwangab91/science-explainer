import sys
from PIL import Image
f=sys.argv[2:];im=Image.new('RGB',(1600,450*((len(f)+1)//2)))
for i,x in enumerate(f):im.paste(Image.open(x).resize((800,450)),((i%2)*800,i//2*450))
im.save(sys.argv[1],quality=85)
