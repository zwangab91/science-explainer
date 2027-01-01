import sys,subprocess,os
os.environ['OMP_NUM_THREADS']='1';os.environ['NUMBA_NUM_THREADS']='1';os.environ.setdefault('ND','600');os.environ.setdefault('NP','1.2e7')
import numpy as np,time
from concurrent.futures import ProcessPoolExecutor as E
from vo import END
SEG=48;TOT=int(END*24);NS=(TOT+SEG-1)//SEG
def seg(k):
    import scenes;s=time.time()
    f=f'cache/seg/{k:03d}.mp4';tmp=f[:-4]+'.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-threads','1','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
    for i in range(k*SEG,min(TOT,(k+1)*SEG)): p.stdin.write((scenes.frame(i/24)*65535).astype(np.uint16).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f); print(k,round(time.time()-s),flush=True)
if __name__=='__main__':
    os.makedirs('cache/seg',exist_ok=True)
    ks=[int(x) for x in sys.argv[1:]] or sorted( [k for k in range(NS) if not os.path.exists(f'cache/seg/{k:03d}.mp4')],key=lambda k:k<20 or 104<=k<=106 or 113<=k<=120 or k>=134)
    with E(4) as e: list(e.map(seg,ks))
    print('done',NS)
