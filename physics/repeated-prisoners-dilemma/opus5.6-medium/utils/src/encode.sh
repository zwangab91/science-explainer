#!/usr/bin/env bash
# encode.sh <frames folder> <mix.wav> <film.mp4>
set -euo pipefail
ffmpeg -v error -y -framerate 24 -i "$1/%06d.jpg" -i "$2" -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 17 -threads 6 \
  -colorspace bt709 -color_range tv -color_primaries bt709 -color_trc bt709 \
  -af "volume=2.6dB,alimiter=level=false:limit=0.75:attack=4:release=60,aresample=48000" -c:a aac -b:a 256k -shortest -movflags +faststart "$3"
