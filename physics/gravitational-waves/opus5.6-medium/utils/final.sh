set -e
cd /tmp/gw; D=PROJECT_FILES/gravitational-waves
python3 - <<'P'
import sys,os; sys.path.insert(0,'/tmp/gw/src')
from table import FR
o=open('/tmp/gw/list.txt','w')
for n,a,b in FR:
    for s in range(a,b,60):
        f=f'/tmp/gw/title/{s:05d}.mp4' if s in(0,60,120,180) else f'/tmp/gw/seg3/{s:05d}.mp4'
        assert os.path.exists(f),f; o.write(f"file '{f}'\n")
P
ffmpeg -y -loglevel error -i mix.wav -af "loudnorm=I=-14.5:TP=-1.2:LRA=9:print_format=summary" -ar 48000 norm.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i norm.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -shortest "Gravitational Waves.mp4"
