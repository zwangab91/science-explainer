#!/bin/bash
# joins the pieces and adds the sound. Uses the published film's own compressed sound when it is there.
set -e; cd "$(dirname "$0")/.."; rm -f work/list.txt; for f in work/seg/?????.mp4; do echo "file 'seg/$(basename "$f")'" >> work/list.txt; done
if [ -f audio/final-mix.m4a ] && [ -z "$REMAKE" ]; then A=(-i audio/final-mix.m4a -c:a copy); else A=(-i audio/mix.wav -c:a aac -b:a 256k -ar 48000); fi
ffmpeg -y -loglevel error -f concat -safe 0 -i work/list.txt "${A[@]}" -map 0:v -map 1:a -filter_threads 4 -vf "hqdn3d=0:0:4.5:4.5,noise=alls=3:allf=t" -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -threads 4 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart -metadata title="Voting Paradoxes" "work/Voting Paradoxes.mp4"
