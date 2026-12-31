#!/usr/bin/env bash
# Draws test frames of the square and the letters, plus one frame each of the map (if setup.sh fetched it), the forks and the lamp
# wall, adds the words, and compares them with a finished film.   bash test.sh "What Is a Bit.mp4"
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; F="$(realpath "$1")"; export WORK="${WORK:-$ROOT/test}"
PREP=1 bash "$ROOT/build.sh"; cd "$WORK"; PY="$ROOT/tools/venv/bin/python"
export PATH="$ROOT/tools/node/bin:$PATH" CHROME="${CHROME:-$ROOT/tools/chrome-headless-shell-linux64/chrome-headless-shell}"
export CHROME_ARGS="${CHROME_ARGS:---enable-unsafe-swiftshader --ignore-gpu-blocklist --font-render-hinting=none --disable-lcd-text --force-color-profile=srgb}"
one(){ (cd $1; node render.mjs out=../fr/$2 w=1920 fps=24 start=$(awk "BEGIN{printf \"%.9f\",$3/24}") end=$(awk "BEGIN{printf \"%.9f\",($3+1)/24}")); }
# frame numbers: 120 = 5.0 s, 1728 = 72.0 s, 3480 = 145.0 s, 4080 = 170.0 s
one web crowd 120; one web crowd 1728; one weblet let 3480; one weblet let 4080
"$PY" forkdrv.py 1920 seg/tf 97; EXTRA="97"
if [ -f sim/ready ]; then "$PY" mapdrv.py A 1920 seg/tm =30,50; "$PY" mapdrv.py P 1920 seg/tm =112; EXTRA="97,30,50,112"; fi
"$PY" - "$F" "5,72,145,170,$EXTRA" <<'P'
import sys,subprocess,glob,numpy as np
film,ts=sys.argv[1],[float(x) for x in sys.argv[2].split(',')];sys.argv=['compose.py','=']
from PIL import Image
from tl import *
from hud import draw
from scipy.ndimage import uniform_filter as u
def ssim(a,b):
    a,b=a.astype(float),b.astype(float);m,n=u(a,8),u(b,8);v,w,c=u(a*a,8)-m*m,u(b*b,8)-n*n,u(a*b,8)-m*n;return float((((2*m*n+6.5)*(2*c+58.5))/((m*m+n*n+6.5)*(v+w+58.5))).mean())
for t in ts:
    f=round(t*FPS);p={5:'fr/crowd/%06d.jpg'%f,72:'fr/crowd/%06d.jpg'%f,145:'fr/let/%06d.jpg'%f,170:'fr/let/%06d.jpg'%f}.get(t) or glob.glob(f'seg/t[fm]_{t:06.2f}.png')[0]
    a=np.clip(draw(f).out(np.asarray(Image.open(p).convert('RGB')).astype(np.float32))+.5,0,255).astype(np.uint8)
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,t-.001):.4f}','-i',film,'-frames:v','1','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
    b=np.frombuffer(r,np.uint8).reshape(1080,1920,3);g=lambda x:x@np.array([.2126,.7152,.0722]);Image.fromarray(a).save(f'test_{t:05.1f}.png')
    print(f'{t:6.1f} s   SSIM {ssim(g(a),g(b)):.4f}   PSNR {10*np.log10(65025/((a.astype(float)-b)**2).mean()):.1f} dB')
P
