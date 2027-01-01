# Track the brightest moving point (a light flash) through consecutive frames and print its speed.
# usage: python3 track_flash.py <folder of consecutive PNG frames> <start time in s> [fps]
# Make the frames with e.g.:  ffmpeg -ss 81 -t 10 -i film.mp4 -vf scale=960:540 -start_number 0 frames/f_%04d.png
import sys, glob, math, numpy as np
from PIL import Image, ImageFilter
folder, t0 = sys.argv[1], float(sys.argv[2]); fps = float(sys.argv[3]) if len(sys.argv) > 3 else 30.0
fs = sorted(glob.glob(folder + '/*.png'))
A = np.stack([np.asarray(Image.open(f).convert('L').filter(ImageFilter.GaussianBlur(2)), dtype=np.float32) for f in fs])
med = np.median(A, axis=0)          # the still background
T = []
for i in range(len(fs)):
    d = A[i] - med
    y, x = np.unravel_index(np.argmax(d), d.shape)
    T.append((t0 + i / fps, x, y, d[y, x]))
step = int(round(fps / 5))
for i in range(0, len(T) - step, step):
    a, b = T[i], T[i + step]
    v = math.hypot(b[1] - a[1], b[2] - a[2]) / (b[0] - a[0])
    print("t=%7.2f  x=%4d y=%4d  speed=%6.1f px/s" % (a[0], a[1], a[2], v))
