# frames.py OUTDIR N...  writes single full-size frames (frame number N, 24 a second) as PNG
import sys,os
import film as X
from eng import read
from PIL import Image
o=sys.argv[1];os.makedirs(o,exist_ok=True)
for n in map(int,sys.argv[2:]): X.frame(n/X.FPS);Image.fromarray(read()).save(f'{o}/{n:05d}.png');print(n,flush=True)
