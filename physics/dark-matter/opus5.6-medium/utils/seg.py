import sys,subprocess,os
K,NF=int(sys.argv[1]),int(sys.argv[2]);o=f'seg/{K:03d}.mp4'
if os.path.exists(o): sys.exit()
from eng import *;import film
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -c:v libx264 -preset faster -crf 15 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(K*120,min(NF,(K+1)*120)): p.stdin.write(np.ascontiguousarray(film.frame(f/24)).tobytes())
p.stdin.close();p.wait();os.rename(f'seg/t{K}.mp4',o)
