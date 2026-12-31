#!/bin/bash
# joins the two-second pieces and the sound mix into the published film
set -e; cd "$(dirname "$0")"; mkdir -p out
MIX=audio/mix.flac; [ -f $MIX ] || ffmpeg -v error -y -i audio/mix.wav -c:a flac -sample_fmt s32 $MIX
for f in $(ls seg/[0-9]*.mp4 | sort); do echo "file '../$f'"; done > out/list.txt
V="-f concat -safe 0 -i out/list.txt"; X="-c:v libx264 -preset medium -profile:v high -b:v 9500k -maxrate 16M -bufsize 24M -threads 4 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 48 -passlogfile out/pass"
ffmpeg -v error -y $V $X -pass 1 -an -f null -
ffmpeg -v error -y $V -i $MIX $X -pass 2 -map 0:v -map 1:a -af "volume=4.2dB,alimiter=limit=0.84:attack=3:release=80:level=disabled,aresample=48000" -c:a aac -b:a 224k -shortest -movflags +faststart -metadata title=Superconductivity out/Superconductivity.mp4
