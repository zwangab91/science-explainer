# seconds 52 to 56 were drawn as four one-second pieces: python seg13.py 0..3
import subprocess,sys,os
j=int(sys.argv[1]);o=f'seg/013_{j}.mp4'
if os.path.exists(o): sys.exit()
import film as X,scenes as S
X.load();X.pickl()
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -c:v libx264 -preset faster -crf 14 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf scale=out_color_matrix=bt709 seg/x{j}.mp4',shell=True,stdin=subprocess.PIPE)
for f in range(13*96+24*j,13*96+24*j+24): S.frame(f/24);p.stdin.write(X.read().tobytes())
p.stdin.close();assert p.wait()==0;os.rename(f'seg/x{j}.mp4',o)
