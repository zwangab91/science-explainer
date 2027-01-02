# Tracks the gold light dot in the two panels of the ball scene and prints its on-screen speed.
import subprocess, numpy as np, sys
t0, dur = float(sys.argv[1]), float(sys.argv[2])
W, H = 1920, 1080
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', 'WORK_FOLDER/film.mp4', '-t', str(dur), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
def dot(img, x0, x1, y0=250, y1=620):
    r = img[y0:y1, x0:x1].astype(int); R, G, B = r[..., 0], r[..., 1], r[..., 2]
    thr = int(sys.argv[3]) if len(sys.argv) > 3 else 240
    m = (R > thr) & (G > thr - 20) & (R - B > 28)   # warm core
    if m.sum() < 6: return None
    ys, xs = np.nonzero(m); return xs.mean() + x0, ys.mean() + y0, m.sum()
A, B_ = [], []; i = 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    img = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    A.append(dot(img, 150, 370)); B_.append(dot(img, 480, 1800)); i += 1
def speeds(T, name):
    v = []
    for k in range(1, len(T)):
        if T[k] is None or T[k - 1] is None: continue
        dx, dy = T[k][0] - T[k - 1][0], T[k][1] - T[k - 1][1]; s = (dx * dx + dy * dy) ** 0.5 * 30
        if s > 20: v.append((s, abs(dy) * 30, abs(dx) * 30))
    v = np.array(v)
    if len(v) == 0: print(name, 'no track'); return
    print(f'{name}: frames tracked {len(v)}; speed median {np.median(v[:,0]):.1f} px/s (p25 {np.quantile(v[:,0],.25):.1f}, p75 {np.quantile(v[:,0],.75):.1f}); vertical median {np.median(v[:,1]):.1f}; sideways median {np.median(v[:,2]):.1f}')
speeds(A, "Ada's panel light"); speeds(B_, "Ben's panel light")
