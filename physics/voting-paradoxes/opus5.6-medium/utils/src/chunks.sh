#!/bin/bash
# renders the film in pieces of 100 frames, 4 at a time; pieces already there are kept
cd "$(dirname "$0")/.."; mkdir -p work/seg; N=$(python3 src/times.py | head -1 | cut -d' ' -f2)
seq 0 100 $((N-1)) | awk -v n=$N '{b=$1+100; if(b>n)b=n; printf "%d %d\n",$1,b}' | NT=1 xargs -P 4 -L 1 bash -c 'f=$(printf work/seg/%05d.mp4 $0); [ -f "$f" ] || nice python3 src/render.py range $0 $1 "$f" 2>>work/render.log'
