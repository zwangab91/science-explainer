import sys,os,subprocess
from main import *
if sys.argv[1]=='s':
    import time
    for a in sys.argv[2:]:
        t0=time.time();d=frame(float(a));Image.frombytes('RGB',(W,H),d).transpose(Image.FLIP_TOP_BOTTOM).save(f'st/{float(a):07.2f}.jpg',quality=88);print(a,round(time.time()-t0,2),flush=True)
else:
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','vflip','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-threads','2',o+'.part.mp4'],stdin=subprocess.PIPE)
    for f in range(a,b):p.stdin.write(frame(f/30))
    p.stdin.close();assert p.wait()==0;os.rename(o+'.part.mp4',o)
