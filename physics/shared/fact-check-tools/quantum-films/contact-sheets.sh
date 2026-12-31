#!/bin/bash
# parallel contact sheets: seek to each 24s block. usage: contact-sheets.sh film dur
d=$1; mkdir -p $d/s
seq 0 24 $2 | xargs -P4 -I{} bash -c 'n=$(printf %02d $(( {}/24+1 ))); ffmpeg -v error -y -threads 1 -ss {} -t 24 -copyts -i '$d'/v.mp4 -vf "fps=1/2:start_time={},scale=640:-2,drawtext=text='"'"'%{pts\:hms}'"'"':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=3x4" -frames:v 1 -q:v 3 '$d'/s/$n.jpg'
