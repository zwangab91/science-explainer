# checks that the present code draws the same frames as the rendered pieces: python3 verify.py K [K...]
import sys,subprocess,numpy as np
from eng import *;import film
for K in map(int,sys.argv[1:]):
    n=min(120,6420-K*120)
    for f in (n//3,n-4):
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str((f-.2)/24) if f else '0','-i',f'seg/{K:03d}.mp4','-frames:v','1','-vf','scale=in_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,'u1').reshape(H,W,3).astype(float)
        film.frame((K*120+f)/24);b=read().astype(float);d=np.abs(a-b);print(K,f,'mean %.2f'%d.mean(),'p99.9 %.0f'%np.percentile(d,99.9),'BAD' if d.mean()>2.5 else 'ok',flush=True)
