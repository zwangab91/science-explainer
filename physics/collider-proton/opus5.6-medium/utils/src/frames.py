# draws one film frame: frames.py 1500 -> frames/1500.png   (sentence times chosen as in seg.py)
import sys,os
n=int(sys.argv[1]);os.environ['CUES']='cues.json' if n//240 in(11,12) else 'cues_first.json'
import film;from eng import *
os.makedirs('frames',exist_ok=True);film.frame(n/30);Image.fromarray(read()).save(f'frames/{n}.png')
