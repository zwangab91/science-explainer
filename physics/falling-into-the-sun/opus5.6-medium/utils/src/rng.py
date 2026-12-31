# render output frames a..b-1 to seg2/<a>.mp4
from eng import *
import sys,subprocess,os,film

a,b=int(sys.argv[1]),int(sys.argv[2]);o=f'seg2/{a}.mp4'
if os.path.exists(o): sys.exit()
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset faster -crf 12 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg2/t{a}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(a,b): film.frame(f/30);p.stdin.write(read().tobytes())
p.stdin.close();p.wait();os.rename(f'seg2/t{a}.mp4',o)
