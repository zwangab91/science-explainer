#!/bin/bash
# bash test.sh published.mp4 : draws test frames (flows needed first) and compares each with the same frame of a film file
set -e; cd "$(dirname "$0")"; F=$(realpath "$1"); mkdir -p out; export OMP_NUM_THREADS=1
T=${T:-"6 50 78 98 136 156 255"}; python3 film.py $T
for t in $T; do P=$(printf "out/st_%06.1f.png" $t); ffmpeg -loglevel error -y -ss $t -i "$F" -frames:v 1 out/ref.png
echo "$t s: $(ffmpeg -i "$P" -i out/ref.png -lavfi ssim -f null - 2>&1 | grep -o 'All:[0-9.]*')"; done
