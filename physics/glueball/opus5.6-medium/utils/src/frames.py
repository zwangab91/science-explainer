# draws one film frame: frames.py 1500 -> frames/1500.png
import sys,os
import film;from eng import *
n=int(sys.argv[1]);os.makedirs('frames',exist_ok=True);film.frame(n/24);Image.fromarray(read()).save(f'frames/{n}.png')
