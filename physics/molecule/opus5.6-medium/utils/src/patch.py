# patch.py K T0 : re-render chunk K from time T0 on, keep earlier frames
import sys,os,subprocess; os.environ['OMP_NUM_THREADS']='2'; sys.path.insert(0,'src'); import film,comp
import numpy as np
K=int(sys.argv[1]); T0=float(sys.argv[2]); W,H=1920,1080; p=f'seg/{K:03d}.mp4'
r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','rawvideo','-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-'],capture_output=True).stdout if T0>K*4 else b''
f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',p+'.p.mp4'],stdin=subprocess.PIPE); n=W*H*3
for i in range(K*96,min(int(comp.TOTAL*24),K*96+96)):
    j=i-K*96; f.stdin.write(comp.frame(i/24).tobytes() if i/24>=T0-1e-6 else r[j*n:(j+1)*n])
f.stdin.close(); f.wait(); os.rename(p+'.p.mp4',p); print('patched',K)
