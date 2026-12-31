import os,sys; os.environ['NUMBA_NUM_THREADS']='1'
import subprocess,time,cv2; cv2.setNumThreads(1)
from film import *
OUT=pp('work/seg',''); os.makedirs(OUT,exist_ok=True); N=int(END*24)
want=range(0,N,48)
if len(sys.argv)>1: want=[s for s in want if any(float(a.split('-')[0])*24<s+48 and s<float(a.split('-')[1])*24 for a in sys.argv[1:])]
for s in want:
    p=f'{OUT}{s:05d}.mp4'
    if os.path.exists(p): continue
    try: fd=os.open(p+'.lock',os.O_CREAT|os.O_EXCL)
    except FileExistsError: continue
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','11','-pix_fmt','yuv420p','-f','mp4',p+'.tmp'],stdin=subprocess.PIPE)
    for i in range(s,min(N,s+48)): ff.stdin.write((frame(i/24)*255+.5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); os.rename(p+'.tmp',p); os.close(fd); os.unlink(p+'.lock'); print(s,N,time.strftime('%H:%M:%S'),flush=True)
