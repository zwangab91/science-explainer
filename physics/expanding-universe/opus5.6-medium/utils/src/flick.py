import sys,subprocess,numpy as np
# frame-to-frame change (mean abs) at 320x180; report isolated spikes and jumps
W,H=320,180
def chk(f):
    b=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf',f'scale={W}:{H}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,'u1').reshape(-1,H,W).astype('f4');d=np.abs(np.diff(a,axis=0)).mean((1,2));m=np.array([np.median(d[max(0,i-6):i+7]) for i in range(len(d))])
    return len(a),[(i+1,round(float(d[i]),1),round(float(m[i]),1)) for i in range(len(d)) if d[i]>2.2*m[i]+1.0],[int(i) for i in np.where(d<.02)[0]][:5]
for f in sys.argv[1:]: print(f,*chk(f))
