import sys
from eng import *;import film
from PIL import Image
o=sys.argv[1];T=[float(x) for x in sys.argv[2:]];A=[]
for t in T: film.frame(t);A.append(Image.fromarray(read()).resize((960,540),Image.LANCZOS))
n=len(A);c=2;r=(n+1)//2;S=Image.new('RGB',(960*c,540*r))
for i,a in enumerate(A): S.paste(a,((i%c)*960,(i//c)*540))
S.save(o,quality=88)
