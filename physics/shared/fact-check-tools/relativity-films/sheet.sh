#!/bin/bash
# Timestamped contact sheet from a film. Usage: bash sheet.sh film start step count tag [width] [columns]
# Reads films/<film>.mp4 and writes sheets/<film>-<tag>.jpg. Needs ffmpeg. (Paths made relative after the check.)
mkdir -p sheets
f=$1; s=$2; st=$3; n=$4; tag=$5; w=${6:-640}; cols=${7:-3}
d=$(mktemp -d)
for ((i=0;i<n;i++)); do t=$(python3 -c "print(round($s+$i*$st,3))")
 lab=$(python3 -c "t=$t;print('%d\\\\:%05.2f'%(t//60,t%60))")
 ffmpeg -v error -ss $t -i films/$f.mp4 -frames:v 1 -vf "scale=$w:-2,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='$lab':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" -y $d/$(printf %03d $i).png & 
 (( (i+1)%4==0 )) && wait
done; wait
ffmpeg -v error -i $d/%03d.png -vf "tile=${cols}x$(( (n+cols-1)/cols ))" -frames:v 1 -q:v 3 -y sheets/$f-$tag.jpg; rm -r $d
