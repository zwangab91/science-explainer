#!/bin/bash
# bash test.sh "path/to/Synchronization.mp4" : draws six frames and compares them with the film
set -e; F=$(realpath "$1"); cd "$(dirname "$0")"; L=${FRAMES:-"290 1300 2350 3650 4950 5450"}
FRAMES="$L" bash build.sh
for i in $L; do ffmpeg -y -v error -ss $(venv/bin/python -c "print(max(0,($i-.3)/24))") -i "$F" -frames:v 1 -vf "scale=in_range=tv:out_range=full:in_color_matrix=bt709,format=rgb24" src/out/cmp.png
 for m in ssim psnr; do echo "frame $i $m $(ffmpeg -hide_banner -i src/out/cmp.png -i "$(printf 'src/fr/%06d.jpg' $i)" -lavfi "[0]format=gbrp[a];[1]format=gbrp[b];[a][b]$m" -f null - 2>&1 | grep -oE '(All|average):[0-9.]+')"; done; done
