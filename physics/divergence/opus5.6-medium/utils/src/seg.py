"""seg.py worker nworkers nframes : draws every nworkers-th piece (48 frames, 2 s each), skipping finished ones. PREV=1: small quick preview, every 3rd frame"""
import sys,subprocess,os
w,nw,NF=map(int,sys.argv[1:4]); pv=os.environ.get('PREV'); d='prev' if pv else 'seg'; n=48
if pv: os.environ.update(RW='640',RH='360')
import film; from eng import W,H,render
st=3 if pv else 1
for K in range(w,(NF+n-1)//n,nw):
    o=f'{d}/{K:03d}.mp4'
    if os.path.exists(o): continue
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {24//st} -i - -c:v libx264 -preset faster -crf 14 -threads 1 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf vflip,scale=out_color_matrix=bt709 {d}/t{K}.mp4',shell=True,stdin=subprocess.PIPE)
    for f in range(K*n,min(NF,(K+1)*n),st): p.stdin.write(render(film.frame(f/24),f))
    p.stdin.close(); assert p.wait()==0; os.rename(f'{d}/t{K}.mp4',o)
