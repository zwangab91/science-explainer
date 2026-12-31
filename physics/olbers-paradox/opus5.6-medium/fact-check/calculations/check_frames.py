"""Measure two things in the film itself. Run: python3 check_frames.py path/to/film.mp4  (needs ffmpeg, numpy, Pillow)
1. Share of the window that is bright star, to compare with the percentage on screen.
2. Brightness of sky, land and lake in the 'same night in microwaves' picture."""
import subprocess,sys,io
import numpy as np
from PIL import Image
def frame(t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',sys.argv[1],'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    return np.asarray(Image.open(io.BytesIO(b)).convert('RGB')).astype(float)
for t in (69,72,73.5):
    a=frame(t)[225:767,296:945];print(f"{t} s: bright share of the window above the plant and books {100*(a[...,0]>190).mean():.0f}%")
a=frame(210)
for n,(y0,y1,x0,x1) in dict(sky=(100,300,300,1500),land=(600,740,300,1500),lake=(850,1000,1100,1700)).items():print(f"210 s: mean pixel value of {n} {a[y0:y1,x0:x1].mean():.0f}")
