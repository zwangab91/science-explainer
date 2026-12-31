import sys,subprocess,os
K,NF=int(sys.argv[1]),int(sys.argv[2]);n=48;o=f'seg/{K:03d}.mp4'
if os.path.exists(o): sys.exit()
import film
from eng import W,H
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -c:v libx264 -preset faster -crf 14 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(K*n,min(NF,(K+1)*n)): p.stdin.write(film.frame(f/24).tobytes())
p.stdin.close();assert p.wait()==0;os.rename(f'seg/t{K}.mp4',o)
