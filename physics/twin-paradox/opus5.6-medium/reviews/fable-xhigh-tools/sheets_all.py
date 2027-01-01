# Build contact sheets of CONSECUTIVE frames (no frame skipped).
# usage: sheets_all.py <start_sec> <end_sec> <cols> <rows> <tilew> <outdir>
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
s0, s1, cols, rows, tw = [int(a) for a in sys.argv[1:6]]
outdir = sys.argv[6]
os.makedirs(outdir, exist_ok=True)
th = tw * 9 // 16
strip = 15
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 12)
per = cols * rows
fps = 30
cmd = ["ffmpeg", "-v", "error", "-ss", str(s0), "-i", "WORK_FOLDER/film.mp4", "-t", str(s1 - s0),
       "-vf", f"scale={tw}:{th}:flags=lanczos", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
n = s0 * fps
sheet = None; k = 0
def flush(sheet, first):
    out = f"{outdir}/s_{first // fps:04d}.jpg" if per == fps else f"{outdir}/s_{first:06d}.jpg"
    sheet.save(out, quality=82)
while True:
    buf = p.stdout.read(tw * th * 3)
    if len(buf) < tw * th * 3: break
    if k == 0:
        sheet = Image.new("RGB", (cols * tw, rows * (th + strip)), (0, 0, 0)); d = ImageDraw.Draw(sheet); first = n
    im = Image.frombuffer("RGB", (tw, th), buf)
    x, y = (k % cols) * tw, (k // cols) * (th + strip)
    sheet.paste(im, (x, y + strip))
    sec = n / fps
    d.text((x + 3, y + 1), f"#{n}  {int(sec // 60)}:{sec % 60:05.2f}", fill=(255, 255, 0), font=font)
    k += 1; n += 1
    if k == per:
        flush(sheet, first); k = 0
if k: flush(sheet, first)
print("done", n)
