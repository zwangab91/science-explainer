# Draws single film frames as PNG: python3 one.py 100 2000 ...
import sys,os,time;import film;from PIL import Image
os.makedirs('stills',exist_ok=True)
for f in map(int,sys.argv[1:]):
    t=time.time();Image.fromarray(film.frame(f/24)).save(f'stills/{f:06d}.png');print('frame',f,'drawn in',round(time.time()-t,1),'s',flush=True)
