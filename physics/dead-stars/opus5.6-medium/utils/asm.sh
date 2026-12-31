#!/bin/bash
# join the 58 parts, add sound and captions
set -e
for s in seg/[0-9]*.mp4; do echo "file '$s'"; done > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i audio/final.wav -i out/film.srt -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -aac_coder fast -b:a 256k -c:s mov_text -metadata:s:s:0 language=eng -metadata title="What Holds Up a Dead Star?" -movflags +faststart out/film.mp4
