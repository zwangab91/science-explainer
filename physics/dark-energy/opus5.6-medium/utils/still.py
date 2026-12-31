import sys,os,film
from PIL import Image
for a in sys.argv[1:]:Image.fromarray(film.frame(float(a))).save(f'st/{float(a):06.1f}.jpg',quality=88)
