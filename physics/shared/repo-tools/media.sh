#!/bin/bash
# usage: media.sh folder  -> json + sheet + poster
f=$1; P=PROJECT_FILES/${2:-$f}; O=/tmp/w/media/$f
if [ -f $P/$f.mp4 ]; then m=$P/$f.mp4; else m=$(ls $P/*.mp4 | head -1); fi
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$m")
r=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate -of csv=p=0 "$m")
mkdir -p $O.d
for i in $(seq 0 19); do t=$(python3 -c "print(max(0.5,$d*($i+0.5)/20))"); ffmpeg -v error -y -ss $t -i "$m" -frames:v 1 -vf "scale=480:-2" -q:v 3 $O.d/$(printf %02d $i).jpg </dev/null; done
ffmpeg -v error -y -framerate 1 -i $O.d/%02d.jpg -vf tile=4x5:padding=6:color=black -frames:v 1 -q:v 4 $O-sheet.jpg </dev/null
q=$(python3 -c "print($d*0.35)"); [ $f = twin-paradox ] && q=297; [ $f = twin-paradox-the-numbers ] && q=480; ffmpeg -v error -y -ss $q -i "$m" -frames:v 1 -vf scale=1280:-2 -q:v 4 $O-poster.jpg </dev/null
s=$(sha256sum "$m"|cut -d' ' -f1)
python3 - "$m" "$d" "$r" "$s" $O.json <<'P'
import sys,json,os
m,d,r,s,o=sys.argv[1:]
json.dump(dict(file=os.path.basename(m),dur=float(d),stream=r,sha=s,size=os.path.getsize(m),mt=os.path.getmtime(m)),open(o,'w'))
P
