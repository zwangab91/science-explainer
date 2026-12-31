#!/bin/bash
set -e; cd "$(dirname "$0")/src"
ls seg/[0-9]*.mp4 | sort | sed "s#^seg/#file '#;s#\$#'#" > seg/list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i seg/list.txt -i audio/mix.wav -map 0:v -map 1:a -af "volume=4.3dB,alimiter=limit=0.89:level=false" -c:v libx264 -preset slow -b:v 9.5M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart out/film.mp4
