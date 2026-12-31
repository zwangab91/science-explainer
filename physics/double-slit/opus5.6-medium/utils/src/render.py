# Draws the film in 128 pieces of 48 frames (2 s), several at once, into seg/000.mp4 ... seg/127.mp4. Pieces that exist are kept.
# Arguments: piece numbers to draw (none = all). WORKERS = how many at once (default: number of cores).
import root,sys,os,subprocess,numpy as np
from multiprocessing import Pool
SEG=48
def seg(k):
    from film import frame,END,FPS
    o=f'seg/{k:03d}.mp4';tmp=f'seg/tmp_{k:03d}.mp4'
    if os.path.exists(o): return
    N=int(END*FPS);p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-threads','1',tmp],stdin=subprocess.PIPE)
    for f in range(k*SEG,min(N,k*SEG+SEG)): p.stdin.write(np.ascontiguousarray(frame(f/FPS)).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,o);print('piece',k,'done',flush=True)
if __name__=='__main__':
    ks=[int(x) for x in sys.argv[1:]] or list(range(128))
    with Pool(int(os.environ.get('WORKERS') or os.cpu_count())) as p: list(p.imap_unordered(seg,ks,1))
