#!/bin/bash
# join the pieces, set loudness, encode. The published film's sound (audio/final-mix.m4a) is used unless REMAKE=1.
set -e
n=$(ls seg/[0-9]*.mp4 | wc -l); [ "$n" = 136 ] || { echo "expected 136 pieces, found $n"; exit 1; }
ls seg/[0-9]*.mp4 | sed "s/.*/file '&'/" > list.txt
V="-c:v libx264 -preset faster -b:v 9.5M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart"
if [ "$REMAKE" != 1 ] && [ -f audio/final-mix.m4a ]; then
  ffmpeg -y -loglevel error -f concat -i list.txt -i audio/final-mix.m4a -map 0:v -map 1:a -c:a copy $V out/film.mp4
else
  ffmpeg -y -loglevel error -f concat -i list.txt -i audio/mix.wav -filter_complex "[1:a]loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" $V -c:a aac -b:a 256k out/film.mp4
fi
