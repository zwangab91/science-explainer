import os;R0=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import sys,os,subprocess
from multiprocessing import Pool
SEG=48;OUT=R0+'work/seg/'
def do(s):
    from film import frame,END,FPS,W,H
    N=int(round(END*FPS));fn=f'{OUT}{s:04d}.mp4'
    if os.path.exists(fn):return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','medium','-crf','15','-threads','1','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','48','-f','mp4',fn+'.tmp'],stdin=subprocess.PIPE)
    for f in range(s*SEG,min(N,(s+1)*SEG)):p.stdin.write(frame(f/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename(fn+'.tmp',fn);print(s,flush=True)
if __name__=='__main__':
    from tl import END,FPS
    os.makedirs(OUT,exist_ok=True);ns=(int(round(END*FPS))+SEG-1)//SEG;S0=[int(x) for x in sys.argv[1:]] or range(ns);print('segs',ns,flush=True)
    with Pool(4,maxtasksperchild=8) as p:list(p.imap_unordered(do,S0,1))
    print('DONE',flush=True)
