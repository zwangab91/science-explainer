# draws single film frames as PNG: python frames.py OUTDIR 100 2000 ...   (one frame of run-up before each)
import sys
import film as X,scenes as S
from PIL import Image
X.load();X.pickl()
for n in map(int,sys.argv[2:]):
    X.curve(n//96)
    for f in(max(n-1,0),n): S.frame(f/X.FPS);a=X.read()
    Image.fromarray(a).save(f'{sys.argv[1]}/{n}.png')
