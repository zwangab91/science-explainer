"""Render single frames at full size and compare them with a finished mp4.
Usage: python src/compare.py film.mp4 SECONDS [SECONDS ...]   (needs steps 1 to 4 of build.sh: STOP=prepare bash build.sh)"""
import sys,os,subprocess,re,time
from film import *
from PIL import Image
def f(t):
    n=round(t*FPS);s=time.time();p=f'{ROOT}/out/test/{n:05d}.png';Image.fromarray(frame_at(n/FPS)).save(p);s=time.time()-s
    q=p.replace('.png','_film.png');subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,(n-.5)/FPS)),'-i',sys.argv[1],'-frames:v','1','-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24',q],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-i',q,'-lavfi','[0]split[a][b];[1]split[c][d];[a][c]ssim;[b][d]psnr','-f','null','-'],capture_output=True,text=True).stderr
    return f"{n/FPS:8.3f} s  frame {n:4d}  SSIM {re.search(r'All:([0-9.]+)',r)[1]}  PSNR {re.search(r'average:([0-9.inf]+)',r)[1]} dB  rendered in {s:.0f} s"
if __name__=='__main__':
    os.makedirs(ROOT+'/out/test',exist_ok=True)
    from multiprocessing import Pool
    with Pool(min(4,os.cpu_count())) as p:
        for l in p.imap(f,[float(x) for x in sys.argv[2:]],1):print(l,flush=True)
