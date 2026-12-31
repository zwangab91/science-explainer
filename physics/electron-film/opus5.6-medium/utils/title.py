import subprocess,numpy as np
from scenes1 import *
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','cache/title.mp4'],stdin=subprocess.PIPE)
for i in range(72):
    t=i/24; a=ss(0,.7,t)*(1-ss(2.45,2.95,t)); cam=camera(lerp(26,21,t/3),.3+.05*t,.25)
    c=cloud(cam,R=6,gain=.30); specks(c,cam,S1,np.ones(7000),HC,.30); proton(c,cam,.8); c*=.55*a
    o=finish(c,9000+i); text(o,'What If You Were an Electron?',W/2,H/2,'serif',136,(1,1,1),a)
    if i==36: cv2.imwrite('out/title.jpg',(o[...,::-1].clip(0,1)*255).astype('uint8'))
    p.stdin.write((o.clip(0,1)*65535).astype(np.uint16).tobytes())
p.stdin.close();p.wait()
