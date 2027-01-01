#!/bin/bash
# Draws six frames and compares them with a film file:  bash test.sh "path/to/Nuclear Clocks.mp4"
set -e
F=$(realpath "$1"); cd "$(dirname "$0")/src"; mkdir -p cache out; python3 phys.py >/dev/null; python3 -c "import sets; sets.pack(); import film"
python3 - "$F" <<'P'
import sys,subprocess,numpy as np,film
from scipy.ndimage import gaussian_filter as G
Y=lambda a:np.asarray(a,float)@[.2126,.7152,.0722]
def ssim(a,b):
    g=lambda x:G(x,1.5);ma,mb=g(a),g(b);va,vb,c=g(a*a)-ma*ma,g(b*b)-mb*mb,g(a*b)-ma*mb
    return float((((2*ma*mb+6.5)*(2*c+58.5))/((ma*ma+mb*mb+6.5)*(va+vb+58.5))).mean())
for n in(144,888,1900,2880,4400,5450):
    r=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{(n-.5)/24:.5f}','-i',sys.argv[1],'-fps_mode','passthrough','-frames:v','1','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,check=True).stdout,'u1').reshape(1080,1920,3)
    m=film.frame(n/24);d=((m.astype(float)-r)**2).mean();a,b=Y(m),Y(r);print(f'| {n} ({n/24:.1f} s) | {ssim(a,b):.3f} | {ssim(G(a,2),G(b,2)):.3f} | {10*np.log10(65025/d):.1f} dB |',flush=True)
P
