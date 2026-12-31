import sys,film
from PIL import Image
for a in sys.argv[1:]: Image.fromarray(film.frame(float(a))).save(f'out/hq_{a}.png');print(a)
