import sys,subprocess,os
K=int(sys.argv[1]);N=96
if os.path.exists(f'seg/{K:03d}.mp4'): sys.exit()
import film as X,scenes as S
X.load();X.pickl();NF=int(X.DUR*X.FPS)
for K in map(int,sys.argv[1:]):
    o=f'seg/{K:03d}.mp4'
    if os.path.exists(o) or K*N>=NF: continue
    X.curve(K)
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r {X.FPS} -i - -c:v libx264 -preset faster -crf 14 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
    for f in range(K*N,min(NF,(K+1)*N)): S.frame(f/X.FPS);p.stdin.write(X.read().tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(f'seg/t{K}.mp4',o);print(K,flush=True)
