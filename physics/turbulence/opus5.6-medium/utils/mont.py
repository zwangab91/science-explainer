import sys
from PIL import Image
f=sys.argv[2:];o=Image.new('RGB',(1920,540*((len(f)+1)//2)))
for i,a in enumerate(f): o.paste(Image.open(f'out/st_{float(a):06.1f}.png').resize((960,540)),(i%2*960,i//2*540))
o.save(sys.argv[1],quality=88)
