# draws film frames: frames.py 1500 3000 -> frames/1500.png, frames/3000.png
import sys,os,film;from eng import *
os.makedirs('frames',exist_ok=True)
for n in map(int,sys.argv[1:]): film.frame(n/film.FPS);Image.fromarray(read()).save(f'frames/{n}.png')
