# draws one film frame: frames.py 1500 -> frames/1500.png
import sys,film
from eng import *
n=int(sys.argv[1]);film.frame(n/24);Image.fromarray(read()).save(f'frames/{n}.png')
