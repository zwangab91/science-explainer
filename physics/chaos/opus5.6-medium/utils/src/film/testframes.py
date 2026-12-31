import sys
from PIL import Image
import film
for n in map(int,sys.argv[1:]): Image.fromarray(film.frame(n/24)).save(f'test/new_{n}.png')
