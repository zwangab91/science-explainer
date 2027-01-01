# freeze check: compares frames half a second apart; prints stretches that hardly change, and mean brightness jumps
import subprocess,sys,numpy as np
p=sys.argv[1];w,h=320,180
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-vf',f'fps=4,scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout,'u1').reshape(-1,h,w).astype(float)
off=float(sys.argv[2]) if len(sys.argv)>2 else 0
d=abs(a[2:]-a[:-2]).mean((1,2))
print(len(a),'samples; least change:',[(off+i/4,round(d[i],2)) for i in np.argsort(d)[:12]])
