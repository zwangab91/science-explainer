import sys,os,subprocess,numpy as np
from multiprocessing import Pool
SEG=48
def seg(k):
    from film import frame,END,FPS
    o=f'seg/{k:03d}.mp4'
    if os.path.exists(o): return
    N=int(END*FPS);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1','tmp_%03d.mp4'%k],stdin=subprocess.PIPE)
    for f in range(k*SEG,min(N,k*SEG+SEG)): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename('tmp_%03d.mp4'%k,o);print(k,flush=True)
if __name__=='__main__':
    os.makedirs('seg',exist_ok=True);n=128;ks=[int(x) for x in sys.argv[1:]] or list(range(n))
    with Pool(4) as p: list(p.imap_unordered(seg,ks,1))
