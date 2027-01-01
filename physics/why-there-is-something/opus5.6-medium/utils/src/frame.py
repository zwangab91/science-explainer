# Draws single film frames to PNG: frame.py outdir n n n ...   (used by test.sh)
import sys,os
from eng import *;import film
for n in map(int,sys.argv[2:]): film.frame(n/30);Image.fromarray(read()).save(os.path.join(sys.argv[1],f'{n}.png'))
