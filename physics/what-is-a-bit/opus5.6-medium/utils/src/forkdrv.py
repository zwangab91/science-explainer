import sys,subprocess,numpy as np
from tl import *
W=int(sys.argv[1]) if sys.argv[1].isdigit() else 0;a=CUT['fork']-.6;b=CUT['pope']+.7;t1,t2,t3,e=T('c3',1),T('c3',2),T('c3',3),T('c3',-1)
def grown(t):return 10*sst(t1-.3,t1+2.6,t)**.8+10*sst(t2-.1,t2+1.3,t) 
from scipy.interpolate import PchipInterpolator as P
V=P([a-1,t2+.2,t2+1.3,t3+.3,t3+1.3,e-3.2,e-2.0,e-1.0,b+1],[0,0,4,12,24,150,262,273,273]);dv=V.derivative()
def row(f):
    t=f/FPS;v=float(V(t));d=float(dv(t))/FPS*.7;ns=1 if d<.03 else int(min(20,2+d*12));return f"{f} {grown(t):.4f} {v:.5f} {-1.25+(1.25)*sst(t2-.3,t2+1.2,t)+v if v<3 else v:.5f} {d:.5f} {ns} {sst(e-1.6,e+.2,t):.4f}\n"
if __name__=='__main__':
    H=W*9//16;v=sys.argv[3] if len(sys.argv)>3 else '';pt=None
    if '/' in v:pt=[int(x) for x in v.split('/')];v=''
    sel=[round(float(x)*FPS) for x in v.split(',')] if v else range(round(a*FPS),round(b*FPS))
    if pt:sel=[f for i,f in enumerate(sel) if i*pt[1]//len(sel)==pt[0]]
    rows=''.join(row(f) for f in sel).encode()
    m=subprocess.Popen(['sim/fork',str(W)],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    import threading;threading.Thread(target=lambda:(m.stdin.write(rows),m.stdin.close())).start()
    if v:
        from PIL import Image
        for f in sel:Image.frombytes('RGB',(W,H),m.stdout.read(W*H*3)).save(f'{sys.argv[2]}_{f/FPS:06.2f}.png')
    else:subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv444p',sys.argv[2]],stdin=m.stdout)
