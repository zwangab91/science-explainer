import os as _os;_ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
# seg.py N_segments_total list... : renders 2 s pieces (48 frames) losslessly enough for the final encode
import sys,subprocess,os,json,math
n=48;NF=int(math.ceil(json.load(open(_ROOT+'/src/cues.json'))['dur']*24));K=int(sys.argv[1]);o=f'{_ROOT}/seg/{K:03d}.mp4'
if K*n>=NF or os.path.exists(o):sys.exit()
import film
from eng import W,H
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -c:v libx264 -preset veryfast -crf 11 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709:out_range=tv "{_ROOT}/seg/t{K}.mp4"',shell=True,stdin=subprocess.PIPE)
for f in range(K*n,min(NF,(K+1)*n)):p.stdin.write(film.frame(f/24).tobytes())
p.stdin.close();assert p.wait()==0;os.rename(f'{_ROOT}/seg/t{K}.mp4',o)
