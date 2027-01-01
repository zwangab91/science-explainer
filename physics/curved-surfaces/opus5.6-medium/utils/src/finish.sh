#!/bin/bash
# Joins the pieces and adds the sound. Uses the published film's own sound unless REMAKE=1, which sets the new mix to -14.5 LUFS.
set -euo pipefail; cd "$(dirname "$(readlink -f "$0")")"; mkdir -p ../out
for f in ../seg/????.mp4; do echo "file '$(readlink -f "$f")'"; done > ../out/list.txt
if [ -z "${REMAKE:-}" ] && [ -f ../audio/final-mix.m4a ]; then
ffmpeg -y -loglevel error -f concat -safe 0 -i ../out/list.txt -i ../audio/final-mix.m4a -map 0:v -map 1:a -c copy -movflags +faststart ../out/film.mp4
else
G=$(ffmpeg -hide_banner -i audio/mix.wav -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{print -14.5-v}')
ffmpeg -y -loglevel error -f concat -safe 0 -i ../out/list.txt -i audio/mix.wav -map 0:v -map 1:a -c:v copy -af "volume=${G}dB,alimiter=limit=0.89:level=0,aresample=48000" -c:a aac -b:a 256k -movflags +faststart ../out/film.mp4
fi
