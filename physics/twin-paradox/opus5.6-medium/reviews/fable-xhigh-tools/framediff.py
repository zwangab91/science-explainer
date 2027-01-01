# Per-frame statistics over ALL frames: mean luma, mean abs diff to previous frame, max block diff.
import subprocess, numpy as np, json
W, H = 480, 270
cmd = ["ffmpeg", "-v", "error", "-i", "WORK_FOLDER/film.mp4", "-vf", f"scale={W}:{H}:flags=area", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
prev = None; rows = []
n = 0
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    f = np.frombuffer(b, np.uint8).astype(np.float32).reshape(H, W)
    if prev is None:
        rows.append((n, float(f.mean()), 0.0, 0.0, 0.0))
    else:
        d = np.abs(f - prev)
        # block-wise max of mean diffs (30x30 blocks) to catch local pops
        blk = d[:H // 30 * 30, :W // 30 * 30].reshape(H // 30, 30, W // 30, 30).mean(axis=(1, 3))
        rows.append((n, float(f.mean()), float(d.mean()), float(blk.max()), float((d > 24).mean())))
    prev = f; n += 1
np.save("WORK_FOLDER/framediff.npy", np.array(rows, dtype=np.float32))
print("frames", n)
