import sys,subprocess,os,numpy as np
from concurrent.futures import ProcessPoolExecutor as E
SEG=96;TOT=int(226.0*24);NS=(TOT+SEG-1)//SEG
HALO=(2,3,4,8,34,35,36,37)   # segments of the published film drawn with the soft halo behind small captions
def seg(k):
    import film,core; core.SHADOW=k in HALO
    f=f'cache/seg/{k:03d}.mp4';tmp=f'cache/seg/{k:03d}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-threads','2','-crf','15','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
    for i in range(k*SEG,min(TOT,(k+1)*SEG)): p.stdin.write((film.frame(i/24).clip(0,1)*65535).astype(np.uint16).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,f); print(k,flush=True)
if __name__=='__main__':
    os.makedirs('cache/seg',exist_ok=True)
    ks=[int(x) for x in sys.argv[1:]] or [k for k in range(NS) if not os.path.exists(f'cache/seg/{k:03d}.mp4')]
    with E(4) as e: list(e.map(seg,ks))
