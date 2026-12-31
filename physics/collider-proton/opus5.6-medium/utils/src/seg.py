import sys,subprocess,os
K,NF=int(sys.argv[1]),int(sys.argv[2]);o=f'seg/{K:03d}.mp4'
if os.path.exists(o): sys.exit()
# Pieces 11 and 12 were redrawn after a correction to one sentence; all others keep the sentence times of the first cut (at most 1 ms apart)
os.environ['CUES']='cues.json' if K in(11,12) else 'cues_first.json'
from eng import *;import film
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset faster -crf 15 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(K*240,min(NF,(K+1)*240)): film.frame(f/30);p.stdin.write(read().tobytes())
p.stdin.close();p.wait();os.rename(f'seg/t{K}.mp4',o)
