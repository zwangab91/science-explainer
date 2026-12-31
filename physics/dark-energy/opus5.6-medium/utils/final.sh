#!/bin/bash
# join the 136 pieces, set loudness, attach sound
set -e
ls seg/[0-9]*.mp4 | sed 's/^/file /' > list.txt
G=$(ffmpeg -nostats -hide_banner -i audio/mix.wav -af ebur128 -f null - 2>&1 | grep -E '^ *I:' | tail -1 | awk '{print -14.5-$2}'); echo gain $G
ffmpeg -y -loglevel error -i audio/mix.wav -af "volume=${G}dB,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000" -c:a pcm_s24le audio/final.wav
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/final.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "out/Dark Energy.mp4"
python3 srt.py
