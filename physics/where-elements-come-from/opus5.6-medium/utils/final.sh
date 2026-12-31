#!/bin/bash
# join the segments, set loudness, encode
set -e
ls seg/[0-9]*.mp4 | sort | sed "s/^/file '/;s/$/'/" > list.txt
M=$(ffmpeg -hide_banner -i audio/mix.wav -af loudnorm=I=-14.5:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | grep input_i | grep -o '[-0-9.]*' | tail -1)
G=$(python3 -c "print(round(-14.5-($M),2))"); echo gain $G dB
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i audio/mix.wav -af "volume=${G}dB,alimiter=limit=0.85:attack=4:release=80:level=false" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest out/where-elements-come-from.mp4
