"""Draws frames and compares them with a film: python checks/check-frames.py film.mp4 [frame numbers]"""
import os,sys,subprocess,re
here=os.path.dirname(os.path.abspath(__file__));film=os.path.abspath(sys.argv[1]);ns=[int(x) for x in sys.argv[2:]]
os.environ.update(OMP_NUM_THREADS='1',NUMBA_NUM_THREADS='1');os.environ.setdefault('ND','600');os.environ.setdefault('NP','1.2e7')
os.chdir(here+'/../src');sys.path.insert(0,'.')
from concurrent.futures import ProcessPoolExecutor as E
def go(n):
    import numpy as np,scenes
    a=max((n-.5)/24,0);raw=(scenes.frame(n/24)*65535).astype(np.uint16).tobytes()
    # the same colour conversion as render.py, then both measures against the film's frame
    f='[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[1:v]trim=end_frame=1,setpts=0,split[c][d];[a][c]ssim;[b][d]psnr'
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1080','-r','24','-i','-','-ss',f'{a:.5f}','-t','0.03','-i',film,'-filter_complex',f,'-f','null','-'],input=raw,capture_output=True).stderr.decode()
    return n,float(re.search(r'All:([\d.]+)',e)[1]),re.search(r'average:([\d.a-z]+)',e)[1]
if __name__=='__main__':
    with E(4) as p:
        for n,s,q in p.map(go,ns): print(f'film frame {n:5d} ({n/24:7.3f} s): SSIM {s:.4f}  PSNR {q} dB',flush=True)
