import sys,subprocess,numpy as np
from scipy.ndimage import median_filter
# dead pixel: far darker than the ring 2-3 px round it, on a glow
for s in sys.argv[1:]:
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'seg/{s}.mp4','-vf',"select=not(mod(n\\,8))",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    F=np.frombuffer(raw,np.uint8).reshape(-1,1080,1920).astype(np.int16);hits=[]
    for i,f in enumerate(F):
        r=np.full_like(f,999)
        for dy,dx in((0,3),(0,-3),(3,0),(-3,0),(2,2),(-2,2),(2,-2),(-2,-2)): r=np.minimum(r,np.roll(f,(dy,dx),(0,1)))
        y,x=np.nonzero(r-f>38)
        if len(y): hits.append((i*8,len(y),int(x[0]),int(y[0])))
    print(s,len(hits),hits[:4],flush=True)
