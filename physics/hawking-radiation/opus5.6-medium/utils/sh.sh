python3 t1.py && python3 -c "
from PIL import Image
im=[Image.open(f'../out/s{i}.png') for i in(1,2,3)];c=Image.new('RGB',(960,1620));[c.paste(x,(0,540*i)) for i,x in enumerate(im)];c.save('../out/c.png')"
