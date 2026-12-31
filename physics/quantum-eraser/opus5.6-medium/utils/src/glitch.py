# one-frame change detector: frame i differs from both neighbours while the neighbours agree
import subprocess,sys,numpy as np
W,H=240,136
for f in sys.argv[1:]:
    b=subprocess.run(['ffmpeg','-loglevel','error','-threads','1','-i',f,'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,H,W).astype(float);d=np.abs(a[1:]-a[:-1]).mean((1,2));s=np.abs(a[2:]-a[:-2]).mean((1,2))
    q=np.minimum(d[1:],d[:-1])-s
    for i in np.where(q>.35)[0]: print(f,i+1,round(q[i],2))
print('checked',len(sys.argv)-1)
