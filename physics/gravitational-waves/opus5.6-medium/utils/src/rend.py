# worker: claims chunks of frames and writes lossless-ish segments
import os,sys; os.environ['NUMBA_NUM_THREADS']='1'
import subprocess,time; import cv2; cv2.setNumThreads(1)
from paths import ROOT,WORK
from table import FR
from shots3 import *
import shots1,shots2,shots3
OUT=WORK+'seg3/'; os.makedirs(OUT,exist_ok=True)
sel=sys.argv[1].split(',') if len(sys.argv)>1 else None
for n,a,b in FR:
    if sel and n not in sel: continue
    f=globals()['shot'+n]
    for s in range(a,b,60):
        e=min(b,s+60); p=f'{OUT}{s:05d}.mp4'
        if os.path.exists(p): continue
        try: fd=os.open(p+'.lock',os.O_CREAT|os.O_EXCL)
        except FileExistsError: continue
        if n[0]=='P' and not os.path.exists(ROOT+f'plates/site{"A" if n=="P1" else "B"}.exr') or n=='Q' and not os.path.exists(ROOT+'plates/beam_20.exr'):
            os.close(fd); os.unlink(p+'.lock'); continue
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','-f','mp4',p+'.tmp'],stdin=subprocess.PIPE)
        for i in range(s,e): ff.stdin.write((f(i/24,i)*255+.5).astype(np.uint8).tobytes())
        ff.stdin.close(); ff.wait(); os.rename(p+'.tmp',p); os.close(fd); print(n,s,time.strftime('%H:%M:%S'),flush=True)
