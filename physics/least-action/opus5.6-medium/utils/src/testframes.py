"Draws six frames in film order and compares each with the same frame of a finished film. usage: testframes.py film.mp4 [frame ...]"
import os,sys; os.environ['NUMBA_NUM_THREADS']='1'
import subprocess,re,cv2; cv2.setNumThreads(1)
from film import *
F=[int(x) for x in sys.argv[2:]] or [60,1080,1900,3000,4560,5300]
raw=pp('work/test.yuv'); ref=pp('work/ref.yuv')
for n in F:
    y=(frame(n/24)*255+.5).astype(np.uint8)
    # same colour conversion as the render step
    subprocess.run(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-i','-','-threads','1','-pix_fmt','yuv420p','-f','rawvideo',raw],input=y.tobytes(),check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{max(0,n/24-.01):.4f}','-i',sys.argv[1],'-frames:v','1','-pix_fmt','yuv420p','-f','rawvideo',ref],check=True)
    r=lambda f:subprocess.run(['ffmpeg','-hide_banner',*sum((['-f','rawvideo','-pix_fmt','yuv420p','-s','1920x1080','-i',q] for q in (raw,ref)),[]),'-lavfi',f,'-f','null','-'],capture_output=True,text=True).stderr
    print(f'frame {n:5d}  {n/24:8.3f} s  SSIM',re.search(r'All:([\d.]+)',r('ssim'))[1],' PSNR',re.search(r'average:(\S+)',r('psnr'))[1],flush=True)
