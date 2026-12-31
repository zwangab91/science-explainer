#!/bin/bash
# joins the pieces, sets the loudness, writes the finished film. $1 = output file
set -e
ls seg/[0-9][0-9][0-9].mp4 | sed "s/.*/file '&'/" > join.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i join.txt -i audio/mix.flac -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -threads 4 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af "volume=3.1dB,alimiter=limit=0.80:attack=4:release=60:level=disabled:latency=1,aresample=48000" -c:a aac -b:a 256k -aac_coder twoloop -movflags +faststart -shortest "$1"
