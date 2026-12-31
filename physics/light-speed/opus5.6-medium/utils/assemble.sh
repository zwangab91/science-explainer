set -e
cd /root/film/out
[ "$(ls ch/?????.mp4 | wc -l)" = 93 ] || { echo missing chunks; exit 1; }
{ echo "file 'card.mp4'"; for f in ch/?????.mp4; do echo "file '$f'"; done; } > list.txt
python3 - <<'P'
import soundfile as sf,numpy as np,re
a,_=sf.read('card.wav');b,sr=sf.read('mix.wav');sf.write('full.wav',np.concatenate([a,b]),sr)
s=open('film.srt').read()
def sh(m):
    h,mi,se,ms=map(int,m.groups());t=h*3600+mi*60+se+ms/1000+3.6;return '%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,int(round(t%1*1000))%1000)
open('final.srt','w').write(re.sub(r'(\d\d):(\d\d):(\d\d),(\d{3})',sh,s))
P
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i full.wav -c:v libx264 -preset medium -crf 18 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart -shortest final.mp4
