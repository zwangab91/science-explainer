import sys,time,film
from PIL import Image
for a in sys.argv[1:]:
    z=time.time();Image.fromarray(film.frame(float(a))).save(f'out/s_{float(a):07.2f}.png');print(a,round(time.time()-z,2),flush=True)
