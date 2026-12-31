import sys,time,film
from PIL import Image
for a in sys.argv[1:]:
    t=time.time();Image.fromarray(film.frame(float(a))).save(f'out/hq_{a}.jpg',quality=90);print(a,'%.1f s'%(time.time()-t))
