#!/bin/bash
# join the pieces and add the sound. Uses the published film's own compressed sound (audio/final-mix.m4a) unless the sound was remade (REMIX=1).
set -e; cd "$(dirname "$0")"; mkdir -p out
N=$(python3 -c "import json;print((int(json.load(open('cues.json'))['dur']*24)-1)//48+1)"); G=$(ls seg/[0-9]*.mp4 | wc -l)
[ "$G" = "$N" ] || { echo "only $G of $N pieces are drawn"; exit 1; }
ls seg/[0-9]*.mp4 | sort | sed "s#^seg/#file '#;s#\$#'#" > seg/list.txt
if [ -f audio/final-mix.m4a ] && [ "$REMIX" != 1 ]; then S=(-i audio/final-mix.m4a -c:a copy)
else S=(-i audio/mix.wav -af "volume=4.3dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 256k -ar 48000); fi
ffmpeg -loglevel error -y -f concat -safe 0 -i seg/list.txt "${S[@]}" -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 9.5M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart out/film.mp4
