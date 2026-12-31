import sys,subprocess,numpy as np;sys.path.insert(0,'/home/user/hr/src')
from film import *
for s in map(int,sys.argv[1:]):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'/home/user/hr/out/seg/{s:04d}.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(H,W,3).astype(int);b=np.asarray(frame_at(s*2.0))[...,:3].astype(int);d=abs(a-b).max(2);print(s,'mean',d.mean().round(2),'frac>30',(d>30).mean().round(5),flush=True)
