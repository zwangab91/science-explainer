#!/bin/bash
# join the pieces, set loudness, encode
set -e
n=$(ls seg/[0-9]*.mp4 | wc -l); [ "$n" = 144 ] || { echo "expected 144 pieces, found $n"; exit 1; }
ls seg/[0-9]*.mp4 | sed "s/.*/file '&'/" > list.txt
ffmpeg -y -loglevel error -f concat -i list.txt -i audio/mix.wav -filter_complex "[1:a]loudnorm=I=-14.5:TP=-1.5:LRA=11,aresample=48000[a]" -map 0:v -map "[a]" -c:v libx264 -preset faster -b:v 9.5M -maxrate 16M -bufsize 24M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -movflags +faststart out/film.mp4
