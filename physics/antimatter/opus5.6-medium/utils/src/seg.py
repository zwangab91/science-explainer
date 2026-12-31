import sys,subprocess,os
import film as X
from eng import read,DUR
N=96;NF=int(DUR*X.FPS)
for K in map(int,sys.argv[1:]):
    o=f'seg/{K:03d}.mp4'
    if os.path.exists(o) or K*N>=NF: continue
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r {X.FPS} -i - -c:v libx264 -preset faster -crf 13 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
    for f in range(K*N,min(NF,(K+1)*N)): X.frame(f/X.FPS);p.stdin.write(read().tobytes())
    p.stdin.close();p.wait();os.rename(f'seg/t{K}.mp4',o);print(K,flush=True)
