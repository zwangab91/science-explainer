#!/bin/bash
# frames.sh film out scale cols t1 t2 ... : grab frames in parallel, montage
d=$1; o=$2; sc=$3; c=$4; shift 4; rm -rf tmp_$o; mkdir -p tmp_$o
i=0; for t in "$@"; do i=$((i+1)); printf "%03d %s\n" $i $t; done | xargs -P4 -L1 bash -c 'ffmpeg -v error -y -threads 1 -ss $1 -i '$d'/v.mp4 -frames:v 1 -vf "scale='$sc':-2,drawtext=text='"'"'$1'"'"':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" tmp_'$o'/$0.png'
r=$(( ($#+c-1)/c )); ffmpeg -v error -y -i tmp_$o/%03d.png -vf "tile=${c}x${r}" -frames:v 1 -q:v 2 $o.jpg
