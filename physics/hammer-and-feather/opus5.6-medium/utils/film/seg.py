import sys,subprocess,os
# python3 seg.py <segment number>...  : draws 120-frame pieces of the film and encodes each with x264
import film,cv2
NF=int(film.DUR*24)
for K in map(int,sys.argv[1:]):
    o=f'seg/{K:03d}.mp4'
    if os.path.exists(o): continue
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 16 -threads 1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 seg/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
    for f in range(K*120,min(NF,(K+1)*120)): p.stdin.write(film.frame(f).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(f'seg/t{K}.mp4',o);print(K,flush=True)
