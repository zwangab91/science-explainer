import sys,subprocess,os
K,NF=int(sys.argv[1]),int(sys.argv[2]);o=f'seg/{K:03d}.mp4'
if os.path.exists(o): sys.exit()
try: os.close(os.open(f'seg/{K}.lock',os.O_CREAT|os.O_EXCL))
except FileExistsError: sys.exit()
from eng import *;import film
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset faster -crf 15 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(K*240,min(NF,(K+1)*240)): film.frame(f/30);p.stdin.write(read().tobytes())
p.stdin.close();p.wait();os.rename(f'seg/t{K}.mp4',o)
