# draws single frames of the finished film: one.py OUTDIR n...   (n = frame number in the film, all from the same cut)
import sys
from eng import *
import json,os
P=json.load(open('patch.json'));N=[int(x) for x in sys.argv[2:]]
if 'first' in os.environ.get('CUES',''): import film_first as film;sh=lambda n:n if n<P['ranges'][0][0] else n-P['shift']
else: import film;sh=lambda n:n
for n in N: film.frame(sh(n)/30);Image.fromarray(read()).save(f'{sys.argv[1]}/{n}.png')
