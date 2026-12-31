# Draws single film frames as PNG: python frame.py OUTDIR n1 n2 ...   (n = frame number, 24 a second)
import sys,os
from eng import *;import film
os.makedirs(sys.argv[1],exist_ok=True)
for n in map(int,sys.argv[2:]): film.frame(n/24);Image.fromarray(read()).save(f'{sys.argv[1]}/{n}.png')
