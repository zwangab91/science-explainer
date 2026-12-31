import sys,numpy as np
from PIL import Image
import film
film.LOW=False
for a in sys.argv[2:]:
    if a[0]=='-':continue
    Image.fromarray(film.frame(float(a))).save(__import__('os').environ['T']+f'/st_{float(a):07.2f}.jpg',quality=90)
