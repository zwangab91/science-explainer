# Worker: takes 2-second pieces nobody else has taken, draws them, writes seg/NNNN.mp4. Run four at once.
import sys,subprocess,time
from scenes import *
FPS=24;NF=int(DUR*FPS);SEG=48;D=HERE+'/../seg/';os.makedirs(D,exist_ok=True)
order=range((NF+SEG-1)//SEG)
left=int(os.environ.get('PIECES',10**6))   # stop after this many pieces
for k in order:
    if left<=0:break
    o=D+'%04d.mp4'%k
    if os.path.exists(o):continue
    try:os.close(os.open(D+'%04d.lock'%k,os.O_CREAT|os.O_EXCL))
    except FileExistsError:continue
    t0=time.time();p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',D+'%04d.part.mp4'%k],stdin=subprocess.PIPE)
    for i in range(k*SEG,min((k+1)*SEG,NF)):p.stdin.write(frame(i/FPS).tobytes())
    left-=1;p.stdin.close();assert p.wait()==0;os.rename(D+'%04d.part.mp4'%k,o);os.remove(D+'%04d.lock'%k);print(k,'%.0fs'%(time.time()-t0),flush=True)
