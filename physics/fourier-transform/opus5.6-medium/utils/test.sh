#!/bin/bash
# test.sh film.mp4 : draws six frames and compares them with the same frames of the film
cd "$(dirname "$0")/src"; mkdir -p out; F=$(realpath "$1" 2>/dev/null || echo "$1"); export LP_NUM_THREADS=1
T="5 42 84 119 164 194"; python3 still.py $T
for t in $T; do p=$(printf 'out/s_%07.2f.png' $t); n=$((t*24)); ffmpeg -v error -y -ss $t -i "$F" -frames:v 1 out/ref.png; echo "$t s: $(ffmpeg -hide_banner -i "$p" -i out/ref.png -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')"; done
