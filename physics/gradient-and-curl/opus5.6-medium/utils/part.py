import sys,subprocess,os,time
from scenes import *
i0,i1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; FPS=30
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','vflip','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE)
a=time.time()
for i in range(i0,i1): p.stdin.write(render(frame(i/FPS),i))
p.stdin.close(); assert p.wait()==0; os.rename(out+'.tmp.mp4',out); print(out,i1-i0,round((time.time()-a)/(i1-i0),3),'s/frame',flush=True)
